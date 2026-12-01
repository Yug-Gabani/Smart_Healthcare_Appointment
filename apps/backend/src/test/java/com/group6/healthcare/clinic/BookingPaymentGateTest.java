package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

/**
 * Proves the payment gate on AppointmentService.book() refuses bookings that
 * aren't backed by a PAID PaymentOrder belonging to the same patient, and
 * that a legitimate paid order ties through to the saved appointment and
 * gets its appointment_id written back.
 *
 * Flips app.booking.require-paid-order ON for the duration of each test
 * (the test profile keeps it off by default so other fixtures keep working),
 * and restores the original value afterwards.
 */
@SpringBootTest
@ActiveProfiles("test")
class BookingPaymentGateTest {

    @Autowired AppointmentService appointmentService;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired AppointmentWindowRepository windowRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired PaymentOrderRepository paymentOrderRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;
    @Autowired BookingProperties bookingProperties;

    private boolean originalGate;
    private User patient;
    private User otherPatient;
    private Doctor doctor;
    private DoctorSlot slot;

    @BeforeEach
    void seed() {
        originalGate = bookingProperties.isRequirePaidOrder();
        bookingProperties.setRequirePaidOrder(true);

        appointmentRepository.deleteAll();
        paymentOrderRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        patient = userRepository.save(User.builder()
                .email("pay.patient." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Pay Patient").role(Role.PATIENT).enabled(true).build());
        otherPatient = userRepository.save(User.builder()
                .email("other.patient." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Other Patient").role(Role.PATIENT).enabled(true).build());
        User doctorUser = userRepository.save(User.builder()
                .email("pay.doc." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Pay Doc").role(Role.DOCTOR).enabled(true).build());
        doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId()).fullName("Dr. Pay")
                .specialty("Cardiology").hospital("Test Clinic")
                .rating(new BigDecimal("4.5")).build());
        slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusHours(4))
                .booked(false).build());
    }

    @AfterEach
    void restore() {
        bookingProperties.setRequirePaidOrder(originalGate);
    }

    @Test
    void bookWithoutPaymentOrderIsRejected() {
        var req = new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                ConsultationType.VIDEO, null, /* paymentOrderId */ null);

        assertThatThrownBy(() -> appointmentService.book(patient.getId(), req))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("paymentOrderId is required");

        // Slot must stay free on rejection
        assertThat(slotRepository.findById(slot.getId()).orElseThrow().isBooked()).isFalse();
    }

    @Test
    void bookWithUnpaidOrderIsRejected() {
        PaymentOrder unpaid = paymentOrderRepository.save(PaymentOrder.builder()
                .patientId(patient.getId()).doctorId(doctor.getId())
                .razorpayOrderId("order_test_unpaid_" + UUID.randomUUID())
                .amountPaise(50000L).currency("INR").receipt("rcpt_x")
                .status(PaymentOrder.Status.CREATED).build());

        var req = new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                ConsultationType.VIDEO, null, unpaid.getId());

        assertThatThrownBy(() -> appointmentService.book(patient.getId(), req))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("Payment is not completed");
    }

    @Test
    void bookWithAnotherPatientsPaidOrderIsRejected() {
        PaymentOrder otherOrder = paymentOrderRepository.save(PaymentOrder.builder()
                .patientId(otherPatient.getId()).doctorId(doctor.getId())
                .razorpayOrderId("order_test_other_" + UUID.randomUUID())
                .amountPaise(50000L).currency("INR").receipt("rcpt_y")
                .status(PaymentOrder.Status.PAID).build());

        var req = new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                ConsultationType.VIDEO, null, otherOrder.getId());

        assertThatThrownBy(() -> appointmentService.book(patient.getId(), req))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("different patient");
    }

    @Test
    void bookWithAlreadyLinkedPaidOrderIsRejected() {
        PaymentOrder used = paymentOrderRepository.save(PaymentOrder.builder()
                .patientId(patient.getId()).doctorId(doctor.getId())
                .appointmentId(UUID.randomUUID()) // already pointing at something
                .razorpayOrderId("order_test_used_" + UUID.randomUUID())
                .amountPaise(50000L).currency("INR").receipt("rcpt_z")
                .status(PaymentOrder.Status.PAID).build());

        var req = new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                ConsultationType.VIDEO, null, used.getId());

        assertThatThrownBy(() -> appointmentService.book(patient.getId(), req))
                .isInstanceOf(ConflictException.class)
                .hasMessageContaining("already linked");
    }

    @Test
    void bookWithPaidOrderSucceedsAndLinksBothSides() {
        PaymentOrder paid = paymentOrderRepository.save(PaymentOrder.builder()
                .patientId(patient.getId()).doctorId(doctor.getId())
                .razorpayOrderId("order_test_paid_" + UUID.randomUUID())
                .amountPaise(50000L).currency("INR").receipt("rcpt_ok")
                .status(PaymentOrder.Status.PAID).build());

        var req = new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                ConsultationType.VIDEO, null, paid.getId());

        var booked = appointmentService.book(patient.getId(), req);

        assertThat(booked.id()).isNotNull();
        // Appointment carries the paying order
        var savedAppt = appointmentRepository.findById(booked.id()).orElseThrow();
        assertThat(savedAppt.getPaymentOrderId()).isEqualTo(paid.getId());
        // And the order points back at the appointment
        var reloadedOrder = paymentOrderRepository.findById(paid.getId()).orElseThrow();
        assertThat(reloadedOrder.getAppointmentId()).isEqualTo(booked.id());
        // Appointment is linked to an appointment window with 1 seat booked
        assertThat(savedAppt.getAppointmentWindowId()).isNotNull();
        var window = windowRepository.findById(savedAppt.getAppointmentWindowId()).orElseThrow();
        assertThat(window.getBookedCount()).isEqualTo(1);
    }
}

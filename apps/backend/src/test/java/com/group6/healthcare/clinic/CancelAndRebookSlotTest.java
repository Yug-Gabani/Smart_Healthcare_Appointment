package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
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

/**
 * Regression for the V5 UNIQUE(slot_id) bug: a slot that was booked then
 * cancelled must be bookable again. Before V30 the second booking on the
 * same slot_id tripped ux_appointments_slot even though the slot itself was
 * marked free, because the cancelled appointment row still referenced it.
 */
@SpringBootTest
@ActiveProfiles("test")
class CancelAndRebookSlotTest {

    @Autowired AppointmentService appointmentService;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired AppointmentWindowRepository windowRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;

    private User firstPatient;
    private User secondPatient;
    private Doctor doctor;
    private DoctorSlot slot;

    @BeforeEach
    void seed() {
        appointmentRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        firstPatient = userRepository.save(User.builder()
                .email("rb.pat1." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Rebook Patient 1").role(Role.PATIENT).enabled(true).build());
        secondPatient = userRepository.save(User.builder()
                .email("rb.pat2." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Rebook Patient 2").role(Role.PATIENT).enabled(true).build());
        User doctorUser = userRepository.save(User.builder()
                .email("rb.doc." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Rebook Doc").role(Role.DOCTOR).enabled(true).build());
        doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId()).fullName("Dr. Rebook")
                .specialty("Dermatology").hospital("Test Clinic")
                .rating(new BigDecimal("4.3")).build());
        slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusHours(6))
                .booked(false).build());
    }

    @Test
    void cancelledSlotCanBeBookedAgainByAnotherPatient() {
        // Patient 1 books.
        var first = appointmentService.book(firstPatient.getId(),
                new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                        ConsultationType.VIDEO, null, null));
        assertThat(first.status()).isEqualTo(AppointmentStatus.BOOKED);
        var windowId = appointmentRepository.findById(first.id()).orElseThrow().getAppointmentWindowId();
        assertThat(windowId).isNotNull();
        assertThat(windowRepository.findById(windowId).orElseThrow().getBookedCount()).isEqualTo(1);

        // Patient 1 cancels.
        var cancelled = appointmentService.cancel(firstPatient.getId(), first.id());
        assertThat(cancelled.status()).isEqualTo(AppointmentStatus.CANCELLED);
        assertThat(windowRepository.findById(windowId).orElseThrow().getBookedCount()).isEqualTo(0);

        // Patient 2 picks up the freed seat — this is what the old UNIQUE
        // constraint broke in production.
        var second = appointmentService.book(secondPatient.getId(),
                new BookAppointmentRequest(doctor.getId(), slot.getId(), null,
                        ConsultationType.IN_PERSON, null, null));
        assertThat(second.status()).isEqualTo(AppointmentStatus.BOOKED);
        assertThat(second.patientId()).isEqualTo(secondPatient.getId());
        assertThat(windowRepository.findById(windowId).orElseThrow().getBookedCount()).isEqualTo(1);

        // Two appointment rows now reference the same slot_id — one CANCELLED,
        // one BOOKED. The partial unique index must allow this.
        long rowsOnSlot = appointmentRepository.findAll().stream()
                .filter(a -> a.getSlotId().equals(slot.getId()))
                .count();
        assertThat(rowsOnSlot).isEqualTo(2L);
    }
}

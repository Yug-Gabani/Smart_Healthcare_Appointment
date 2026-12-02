package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.AdminAppointmentItemResponse;
import com.group6.healthcare.clinic.dto.AdminOverviewResponse;
import com.group6.healthcare.clinic.dto.AdminPaymentItemResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentOutbox;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class AdminDashboardServiceUnitTest {

    @Test
    void overviewAllAppointmentsAndAllPaymentsHydrateMatchedAndMissingRefs() {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        HospitalRepository hospRepo = mock(HospitalRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentOrderRepository payRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        PaymentOutboxRepository outboxRepo = mock(PaymentOutboxRepository.class);

        AdminDashboardService svc = new AdminDashboardService(
                docRepo, userRepo, apptRepo, slotRepo, hospRepo, payRepo, refRepo, outboxRepo);

        UUID pId = UUID.randomUUID();
        UUID dId = UUID.randomUUID();
        UUID sId = UUID.randomUUID();
        UUID missingId = UUID.randomUUID();

        User pat = User.builder().id(pId).fullName("Aarav").email("a@b.com").build();
        Doctor doc = Doctor.builder()
                .id(dId).fullName("Dr. Shah").specialty("Cardiology").hospital("City")
                .consultationFee(java.math.BigDecimal.valueOf(700)).status(DoctorStatus.PENDING).build();
        DoctorSlot slot = DoctorSlot.builder().id(sId).slotAt(OffsetDateTime.now().plusDays(1)).build();

        Appointment matched = Appointment.builder()
                .id(UUID.randomUUID()).patientId(pId).doctorId(dId).slotId(sId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.BOOKED)
                .urgency(Urgency.EMERGENCY).chiefComplaint("Pain").build();
        Appointment unmatched = Appointment.builder()
                .id(UUID.randomUUID()).patientId(missingId).doctorId(missingId).slotId(missingId)
                .consultationType(null).status(null).urgency(null).build();

        PaymentOrder paid = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("ord_1").razorpayPaymentId("pay_1")
                .patientId(pId).doctorId(dId).amountPaise(50000L).status(PaymentOrder.Status.PAID).build();
        PaymentOrder partial = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("ord_2")
                .patientId(missingId).doctorId(missingId).amountPaise(50000L).status(PaymentOrder.Status.PARTIALLY_REFUNDED).build();
        PaymentOrder created = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("ord_3")
                .patientId(missingId).doctorId(missingId).amountPaise(50000L).status(null).build();
        PaymentRefund ref = PaymentRefund.builder().refundAmountPaise(25000L).build();

        when(docRepo.count()).thenReturn(2L);
        when(docRepo.countByStatus(DoctorStatus.APPROVED)).thenReturn(1L);
        when(docRepo.countByStatus(DoctorStatus.PENDING)).thenReturn(1L);
        when(userRepo.countByRole(Role.PATIENT)).thenReturn(3L);
        when(apptRepo.count()).thenReturn(2L);
        when(hospRepo.count()).thenReturn(5L);
        when(payRepo.findAll()).thenReturn(List.of(paid, partial, created));
        when(refRepo.findAll()).thenReturn(List.of(ref));
        when(apptRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(matched, unmatched));
        when(payRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(paid, partial, created));
        when(userRepo.findAllById(any())).thenReturn(List.of(pat));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findAllById(any())).thenReturn(List.of(slot));
        when(docRepo.findByStatus(DoctorStatus.PENDING)).thenReturn(List.of(doc));
        when(outboxRepo.countByStatus(PaymentOutbox.Status.PENDING)).thenReturn(1L);

        AdminOverviewResponse overview = svc.getOverview();
        assertThat(overview.stats().totalRevenuePaise()).isEqualTo(100000L);
        assertThat(overview.stats().totalRefundPaise()).isEqualTo(25000L);
        assertThat(overview.recentConsultations()).hasSize(2);
        assertThat(overview.pendingDoctors()).hasSize(1);

        List<AdminAppointmentItemResponse> allAppts = svc.getAllAppointments();
        assertThat(allAppts).hasSize(2);
        assertThat(allAppts.get(0).patientName()).isEqualTo("Aarav");
        assertThat(allAppts.get(1).patientName()).startsWith("Patient (");

        List<AdminPaymentItemResponse> allPays = svc.getAllPayments();
        assertThat(allPays).hasSize(3);
        assertThat(allPays.get(0).doctorName()).isEqualTo("Dr. Shah");
        assertThat(allPays.get(2).status()).isEqualTo("CREATED");
    }
}

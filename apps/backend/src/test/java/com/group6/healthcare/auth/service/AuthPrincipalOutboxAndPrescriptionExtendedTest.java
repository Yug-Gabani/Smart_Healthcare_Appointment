package com.group6.healthcare.auth.service;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.controller.FileController;
import com.group6.healthcare.clinic.dto.CreatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.service.FileStorageService;
import com.group6.healthcare.clinic.service.PrescriptionService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CancelAndRefundResponse;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.NotificationAuditServiceI;
import com.group6.healthcare.payment.service.OutboxEventService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.razorpay.PaymentClient;
import com.razorpay.RazorpayClient;
import com.razorpay.Refund;
import org.json.JSONObject;
import org.junit.jupiter.api.Test;
import org.springframework.core.io.Resource;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.test.util.ReflectionTestUtils;

import java.io.IOException;
import java.time.Instant;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class AuthPrincipalOutboxAndPrescriptionExtendedTest {

    @Test
    void principalCustomUserDetailsAndOutboxFailureCovered() throws Exception {
        User u = User.builder().id(UUID.randomUUID()).email("u@example.com").fullName("User")
                .passwordHash("hash").role(Role.PATIENT).enabled(true).build();
        AppUserPrincipal p = AppUserPrincipal.of(u);
        assertThat(p.getPassword()).isEqualTo("hash");
        assertThat(p.getUsername()).isEqualTo("u@example.com");
        assertThat(p.isAccountNonExpired()).isTrue();
        assertThat(p.isAccountNonLocked()).isTrue();
        assertThat(p.isCredentialsNonExpired()).isTrue();
        assertThat(p.isEnabled()).isTrue();

        UserRepository userRepo = mock(UserRepository.class);
        when(userRepo.findByEmailIgnoreCase("u@example.com")).thenReturn(Optional.of(u));
        CustomUserDetailsService uds = new CustomUserDetailsService(userRepo);
        assertThat(uds.loadUserByUsername("u@example.com").getUsername()).isEqualTo("u@example.com");
        assertThatThrownBy(() -> uds.loadUserByUsername("missing@example.com"))
                .isInstanceOf(UsernameNotFoundException.class);

        ObjectMapper mapper = mock(ObjectMapper.class);
        when(mapper.writeValueAsString(any())).thenThrow(new JsonProcessingException("bad json") {});
        OutboxEventService outboxSvc = new OutboxEventService(mock(com.group6.healthcare.payment.repository.PaymentOutboxRepository.class), mapper);
        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "u@example.com", "User", "Dr. A",
                50000L, "INR", "pay_1", "order_1", Instant.now(), "+919999999999");
        assertThatThrownBy(() -> outboxSvc.recordPaymentSuccessEvent(evt)).isInstanceOf(RuntimeException.class);
    }

    @Test
    void fileControllerGetFileHandlesProbeFailure() throws Exception {
        FileStorageService fs = mock(FileStorageService.class);
        Resource res = mock(Resource.class);
        when(res.getFilename()).thenReturn("report.bin");
        when(res.getFile()).thenThrow(new IOException("virtual resource"));
        when(fs.loadAsResource("report.bin")).thenReturn(res);

        FileController ctrl = new FileController(fs, mock(DoctorRepository.class), mock(AppointmentRepository.class));
        ResponseEntity<Resource> resp = ctrl.getFile("report.bin");
        assertThat(resp.getStatusCode().value()).isEqualTo(200);
        assertThat(resp.getHeaders().getContentType().toString()).isEqualTo("application/octet-stream");
    }

    @Test
    void prescriptionServiceCoversOwnershipAndDraftVisibility() {
        UUID docUserId = UUID.randomUUID();
        UUID otherDocUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID otherDocId = UUID.randomUUID();
        UUID patientId = UUID.randomUUID();
        UUID otherPatientId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID draftId = UUID.randomUUID();

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. A").specialty("Cardiology").build();
        Doctor otherDoc = Doctor.builder().id(otherDocId).userId(otherDocUserId).fullName("Dr. B").specialty("General").build();
        Appointment appt = Appointment.builder().id(apptId).patientId(patientId).doctorId(docId).build();
        Prescription draftRx = Prescription.builder().id(draftId).appointmentId(apptId)
                .patientId(patientId).doctorId(docId).status(PrescriptionStatus.DRAFT).build();

        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);

        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(otherDocUserId)).thenReturn(Optional.of(otherDoc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(rxRepo.findById(draftId)).thenReturn(Optional.of(draftRx));
        when(rxRepo.findByAppointmentIdOrderByCreatedAtAsc(apptId)).thenReturn(List.of(draftRx));
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(patientId)).thenReturn(List.of(draftRx));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(draftId)).thenReturn(List.of());
        when(userRepo.findById(patientId)).thenReturn(Optional.of(User.builder().id(patientId).fullName("Pat").build()));

        PrescriptionService svc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);

        assertThatThrownBy(() -> svc.createDraft(otherDocUserId, new CreatePrescriptionRequest(
                apptId, "notes", List.of(new PrescriptionItemDto(null, "Drug", "5mg", "OD", "5d", null, List.of())))))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.createDraft(docUserId, new CreatePrescriptionRequest(
                apptId, "notes", List.of(new PrescriptionItemDto(null, "Drug", "5mg", "OD", "5d", null, List.of())))))
                .isInstanceOf(ConflictException.class);

        assertThatThrownBy(() -> svc.get(draftId, patientId, null)).isInstanceOf(ResourceNotFoundException.class);
        assertThatThrownBy(() -> svc.get(draftId, null, otherDocUserId)).isInstanceOf(BusinessRuleException.class);
        PrescriptionResponse docView = svc.get(draftId, null, docUserId);
        assertThat(docView.id()).isEqualTo(draftId);

        assertThat(svc.listForPatient(patientId)).isEmpty();
        assertThatThrownBy(() -> svc.listForAppointment(apptId, otherPatientId, null)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.listForAppointment(apptId, null, otherDocUserId)).isInstanceOf(BusinessRuleException.class);
        assertThat(svc.listForAppointment(apptId, patientId, null)).isEmpty();
        assertThat(svc.listForAppointment(apptId, null, docUserId)).hasSize(1);
    }

    @Test
    void refundServiceCoversLiveClientAndNonRefundablePaths() throws Exception {
        UUID apptId = UUID.randomUUID();
        UUID patientId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PaymentOrderRepository orderRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refundRepo = mock(PaymentRefundRepository.class);
        NotificationAuditServiceI auditSvc = mock(NotificationAuditServiceI.class);
        PaymentService paymentSvc = mock(PaymentService.class);

        RefundService svc = new RefundService(apptRepo, slotRepo, docRepo, orderRepo, refundRepo, auditSvc, paymentSvc);

        Appointment appt = Appointment.builder().id(apptId).patientId(patientId).doctorId(UUID.randomUUID())
                .slotId(slotId).status(AppointmentStatus.CONFIRMED).build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).booked(true).build();
        PaymentOrder order = PaymentOrder.builder().id(UUID.randomUUID()).appointmentId(apptId).patientId(patientId)
                .razorpayOrderId("order_live_1").razorpayPaymentId("pay_live_99").amountPaise(50000L)
                .status(PaymentOrder.Status.PAID).build();

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(orderRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(order));
        when(refundRepo.save(any())).thenAnswer(inv -> {
            PaymentRefund r = inv.getArgument(0);
            r.setId(UUID.randomUUID());
            return r;
        });

        RazorpayClient rzp = new RazorpayClient("rzp_test_1", "sec");
        PaymentClient payClient = mock(PaymentClient.class);
        ReflectionTestUtils.setField(rzp, "payments", payClient);
        when(payClient.refund(any(String.class), any(JSONObject.class)))
                .thenReturn(new Refund(new JSONObject("{\"id\":\"rfnd_live_1\",\"status\":\"processed\"}")));
        when(paymentSvc.getRazorpayClient()).thenReturn(rzp);

        CancelAndRefundResponse liveResp = svc.processCancelAndRefund(apptId, patientId, new CancelAndRefundRequest("busy", 18.0));
        assertThat(liveResp.tier()).isEqualTo(RefundTier.PARTIAL_50);
        assertThat(liveResp.refundId()).isEqualTo("rfnd_live_1");

        appt.setStatus(AppointmentStatus.CONFIRMED);
        order.setAmountPaise(0L);
        order.setRazorpayPaymentId("pay_live_free");
        CancelAndRefundResponse freeResp = svc.processCancelAndRefund(apptId, patientId, new CancelAndRefundRequest(null, null));
        assertThat(freeResp.tier()).isEqualTo(RefundTier.FREE_CONSULTATION);
        assertThat(freeResp.refundStatus()).isEqualTo("COMPLIMENTARY");
    }
}

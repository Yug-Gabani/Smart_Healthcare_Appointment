package com.group6.healthcare.payment.service;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.payment.controller.PaymentController;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CancelAndRefundResponse;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Duration;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class PaymentExtendedAndEmailTest {

    @Test
    void paymentServiceReceiptByAppointmentSnapshotAndController() {
        PaymentOrderRepository orderRepo = mock(PaymentOrderRepository.class);
        OutboxEventService outbox = mock(OutboxEventService.class);
        OutboxPublisherService pub = mock(OutboxPublisherService.class);
        PdfReceiptGeneratorService pdf = new PdfReceiptGeneratorService();
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentReceiptEmailService email = mock(PaymentReceiptEmailService.class);

        PaymentService svc = new PaymentService(orderRepo, userRepo, docRepo, pdf, email);
        ReflectionTestUtils.setField(svc, "outboxEventService", outbox);
        ReflectionTestUtils.setField(svc, "outboxPublisherService", pub);
        ReflectionTestUtils.setField(svc, "appointmentRepository", apptRepo);
        ReflectionTestUtils.setField(svc, "slotRepository", slotRepo);
        svc.setCredentials("rzp_test_abc", "secret_xyz");

        UUID apptId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        // 1. Existing PaymentOrder linked to appointment
        PaymentOrder po = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_123").razorpayPaymentId("pay_123")
                .patientId(patId).doctorId(docId).appointmentId(apptId).amountPaise(50000L).currency("INR")
                .createdAt(Instant.now()).build();
        when(orderRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(po));
        when(orderRepo.findByRazorpayOrderId("order_123")).thenReturn(Optional.of(po));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Aarav").email("a@b.com").phone("+919876543210").build()));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).fullName("Shah").specialty("Cardio").build()));

        assertThat(svc.getReceiptPdfByAppointmentId(apptId)).isNotEmpty();
        assertThat(svc.getOrderByRazorpayId("order_123")).isPresent();
        assertThat(svc.resolveSnapshot(null).patientName()).isEqualTo("PulseCare Patient");

        // 2. No PaymentOrder -> synthetic receipt from appointment + doctor + user + slot
        UUID appt2 = UUID.randomUUID();
        Appointment a = Appointment.builder().id(appt2).doctorId(docId).patientId(patId).slotId(slotId).createdAt(OffsetDateTime.now()).build();
        when(orderRepo.findByAppointmentId(appt2)).thenReturn(Optional.empty());
        when(apptRepo.findById(appt2)).thenReturn(Optional.of(a));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).slotAt(OffsetDateTime.now()).build()));
        assertThat(svc.getReceiptPdfByAppointmentId(appt2)).isNotEmpty();

        // 3. PaymentController delegation
        NotificationAuditService auditSvc = mock(NotificationAuditService.class);
        RefundService refundSvc = mock(RefundService.class);
        PaymentController ctrl = new PaymentController(svc, auditSvc, refundSvc);
        AppUserPrincipal p = mock(AppUserPrincipal.class);
        when(p.getId()).thenReturn(patId);

        when(orderRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(orderRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(po));
        when(refundSvc.getRefundDetails(apptId)).thenReturn(Optional.of(PaymentRefund.builder().build()));
        when(refundSvc.processCancelAndRefund(any(), any(), any())).thenReturn(new CancelAndRefundResponse(
                apptId, "CANCELLED", "rfnd_1", "pay_123", 50000L, 50000L, 0L, 100,
                RefundTier.FULL_100, "PROCESSED", "Full refund", OffsetDateTime.now(), OffsetDateTime.now(), 25.0));

        assertThat(ctrl.createOrder(p, new CreatePaymentOrderRequest(50000L, "Aarav", "a@b.com", "+919876543210", docId, patId, apptId, "10:00 AM")).getStatusCode().value()).isEqualTo(201);
        assertThat(ctrl.verifyPayment(new VerifyPaymentRequest("order_sb_1", "pay_sb_1", "sandbox_signature")).getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getReceiptPdf("order_123").getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getReceiptPdfByAppointmentId(apptId).getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getPharmacyReceiptPdf(UUID.randomUUID()).getStatusCode().value()).isEqualTo(404);

        PharmacyCommerceOrderService pharmaSvc = mock(PharmacyCommerceOrderService.class);
        when(pharmaSvc.generateInvoicePdfPublic(any())).thenReturn("%PDF".getBytes());
        ReflectionTestUtils.setField(ctrl, "pharmacyOrderService", pharmaSvc);
        assertThat(ctrl.getPharmacyReceiptPdf(UUID.randomUUID()).getStatusCode().value()).isEqualTo(200);

        assertThat(ctrl.getAllOrders().getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getOrderById("order_123").getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getOrderNotificationAudit("order_123").getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getGlobalNotificationAudit().getStatusCode().value()).isEqualTo(200);
        assertThat(ctrl.getRefundPreview(p, apptId, 25.0).getStatusCode().value()).isEqualTo(200);
        ctrl.cancelAndRefund(p, apptId, new CancelAndRefundRequest("busy", 25.0));
        assertThat(ctrl.getRefundStatus(apptId).getStatusCode().value()).isEqualTo(200);
    }

    @Test
    void paymentReceiptEmailAndWhatsAppCoverSmtpDlqRedisAndProviders() {
        PdfReceiptGeneratorService pdfGen = new PdfReceiptGeneratorService();
        PaymentReceiptEmailService svc = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(svc, "pdfGeneratorService", pdfGen);

        NotificationAuditService audit = mock(NotificationAuditService.class);
        WhatsAppNotificationService wa = mock(WhatsAppNotificationService.class);
        MinioStorageService minio = mock(MinioStorageService.class);
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        when(ops.setIfAbsent(any(), any(), any(Duration.class))).thenReturn(true).thenReturn(false);

        JavaMailSender mailSender = mock(JavaMailSender.class);
        MimeMessage mime = mock(MimeMessage.class);
        when(mailSender.createMimeMessage()).thenReturn(mime);

        ReflectionTestUtils.setField(svc, "auditService", audit);
        ReflectionTestUtils.setField(svc, "whatsAppService", wa);
        ReflectionTestUtils.setField(svc, "minioStorageService", minio);
        ReflectionTestUtils.setField(svc, "redisTemplate", redis);
        ReflectionTestUtils.setField(svc, "mailSender", mailSender);
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        ReflectionTestUtils.setField(svc, "mailPassword", "apppass");
        when(wa.sendPaymentReceipt(any())).thenReturn(true);
        when(wa.sendSmsReceipt(any())).thenReturn(true, false).thenThrow(new RuntimeException("SMS fail"));

        svc.init();
        svc.onPaymentSuccess(null);

        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_1", "order_live_1", Instant.now(), "+919876543210", "10:00 AM");
        svc.onPaymentSuccess(evt);
        verify(mailSender).send(mime);
        verify(audit).recordLog(eq("order_live_1"), any(), eq(NotificationAuditLog.Channel.SMS),
                eq("+919876543210"), eq(NotificationAuditLog.Status.DELIVERED), any());

        // Duplicate blocked by Redis
        svc.onPaymentSuccess(evt);
        assertThat(svc.getReceivedEvents()).hasSize(1);
        assertThat(svc.getProcessedPayments()).isEmpty(); // Redis branch used

        // Distinct events cover SMS PENDING + SMS FAILED exception branches and null auditService
        when(ops.setIfAbsent(eq("payment:notified:pay_live_sms_pending"), any(), any(Duration.class))).thenReturn(true);
        svc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_sms_pending", "order_live_sms_pending", Instant.now(), "+919876543210", "10:00 AM"));
        verify(audit).recordLog(eq("order_live_sms_pending"), any(), eq(NotificationAuditLog.Channel.SMS),
                eq("+919876543210"), eq(NotificationAuditLog.Status.PENDING), any());

        when(ops.setIfAbsent(eq("payment:notified:pay_live_sms_err"), any(), any(Duration.class))).thenReturn(true);
        svc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_sms_err", "order_live_sms_err", Instant.now(), "+919876543210", "10:00 AM"));
        verify(audit).recordLog(eq("order_live_sms_err"), any(), eq(NotificationAuditLog.Channel.SMS),
                eq("+919876543210"), eq(NotificationAuditLog.Status.FAILED), any());

        // HTML-escaping & null/blank field rendering in redesigned booking email
        ReflectionTestUtils.setField(svc, "appBaseUrl", null);
        ReflectionTestUtils.setField(svc, "publicApiUrl", " ");
        when(ops.setIfAbsent(eq("payment:notified:pay_live_html_nulls"), any(), any(Duration.class))).thenReturn(true);
        svc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat & <Test> \"U\"", " ", 50000L, "INR",
                "pay_live_html_nulls", "order_live_html_nulls", null, "+919876543210", null));

        // Null auditService on SMS throw branch
        ReflectionTestUtils.setField(svc, "auditService", null);
        when(ops.setIfAbsent(eq("payment:notified:pay_live_sms_noaudit"), any(), any(Duration.class))).thenReturn(true);
        svc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_sms_noaudit", "order_live_sms_noaudit", Instant.now(), "+919876543210", "10:00 AM"));
        ReflectionTestUtils.setField(svc, "auditService", audit);

        // Failure on non-sim order throws for Kafka retry/DLQ
        when(ops.setIfAbsent(eq("payment:notified:pay_live_2"), any(), any(Duration.class))).thenReturn(true);
        doThrow(new RuntimeException("SMTP fail")).when(mailSender).send(any(MimeMessage.class));
        PaymentSuccessEvent failEvt = new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_2", "order_live_2", Instant.now(), "+919876543210", "10:00 AM");
        assertThatThrownBy(() -> svc.onPaymentSuccess(failEvt)).isInstanceOf(RuntimeException.class);

        svc.onDeadLetterEvent(null);
        svc.onDeadLetterEvent(failEvt);
        verify(audit).recordLog(eq("order_live_2"), any(), eq(NotificationAuditLog.Channel.DLQ), any(), any(), any());

        // WhatsApp enabled with no configured credentials returns false cleanly
        WhatsAppNotificationService waReal = new WhatsAppNotificationService();
        ReflectionTestUtils.setField(waReal, "whatsappEnabled", true);
        assertThat(waReal.sendPaymentReceipt(evt)).isFalse();
    }
}

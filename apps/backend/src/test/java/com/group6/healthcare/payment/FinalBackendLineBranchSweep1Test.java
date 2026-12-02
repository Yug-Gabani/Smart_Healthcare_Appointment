package com.group6.healthcare.payment;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.clinic.controller.ConsultationController;
import com.group6.healthcare.clinic.dto.AdminOverviewResponse;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSessionResponse;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.QueueAuditEvent;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.clinic.service.QueueEmailService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.GlobalExceptionHandler;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.config.JwtProperties;
import com.group6.healthcare.config.MailConfig;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.NotificationAuditLogRepository;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.NotificationAuditServiceI;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.pharmacy.dto.CartItemResponse;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.MedicineCategory;
import com.group6.healthcare.pharmacy.entity.PharmacyCart;
import com.group6.healthcare.pharmacy.entity.PharmacyCartItem;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrder;
import com.group6.healthcare.pharmacy.service.PharmacyInvoicePdfService;
import com.group6.healthcare.user.controller.ComplianceController;
import com.group6.healthcare.user.dto.DataExportResponse;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.group6.healthcare.user.service.ComplianceService;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpHeaders;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.web.multipart.MaxUploadSizeExceededException;
import org.springframework.web.servlet.resource.NoResourceFoundException;

import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.Deque;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class FinalBackendLineBranchSweep1Test {

    @Test
    void paymentServiceRefreshSnapshotOrdersAndTestbenchCovered() {
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PdfReceiptGeneratorService pdfSvc = mock(PdfReceiptGeneratorService.class);
        PaymentReceiptEmailService emailSvc = mock(PaymentReceiptEmailService.class);

        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, emailSvc);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "prod");
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_initial");
        ReflectionTestUtils.setField(paySvc, "razorpayKeySecret", "sec_initial");

        // Reads application.yml safely (no .env exists in workspace) & idempotent second call
        paySvc.refreshCredentialsIfChanged();
        paySvc.refreshCredentialsIfChanged();
        assertThat(paySvc.getRazorpayKeyId()).isNotBlank();
        assertThat(paySvc.getRazorpayKeySecret()).isNotBlank();

        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        PaymentOrder po = PaymentOrder.builder()
                .id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .razorpayOrderId("order_snap_1").razorpayPaymentId("pay_snap_1")
                .amountPaise(50000L).currency("INR").status(PaymentOrder.Status.PAID).build();

        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder()
                .id(patId).fullName("Pat").email("pat@e.com").phone("9876543210").build()));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder()
                .id(docId).fullName("Dr. S").specialty("Neuro").build()));
        Map<String, PaymentOrder> savedByOrderId = new HashMap<>();
        savedByOrderId.put("order_snap_1", po);
        when(poRepo.save(any(PaymentOrder.class))).thenAnswer(inv -> {
            PaymentOrder saved = inv.getArgument(0);
            if (saved.getId() == null) saved.setId(UUID.randomUUID());
            if (saved.getRazorpayOrderId() != null) savedByOrderId.put(saved.getRazorpayOrderId(), saved);
            return saved;
        });
        when(poRepo.findByRazorpayOrderId(anyString()))
                .thenAnswer(inv -> Optional.ofNullable(savedByOrderId.get(inv.getArgument(0))));
        when(poRepo.findByRazorpayOrderIdForUpdate(anyString()))
                .thenAnswer(inv -> Optional.ofNullable(savedByOrderId.get(inv.getArgument(0))));
        when(poRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(po));
        when(pdfSvc.generateReceiptPdf(any())).thenReturn(new byte[] {1, 2});

        assertThat(paySvc.getAllOrders()).hasSize(1);
        assertThat(paySvc.getReceiptPdf("order_snap_1")).containsExactly(1, 2);

        // Fallback when user/doctor absent in DB
        PaymentOrder poMissing = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_snap_missing")
                .amountPaise(10000L).currency("INR").status(PaymentOrder.Status.PAID).build();
        savedByOrderId.put("order_snap_missing", poMissing);
        assertThat(paySvc.getReceiptPdf("order_snap_missing")).containsExactly(1, 2);

        PaymentTestbenchController tb = new PaymentTestbenchController(
                paySvc, poRepo, userRepo, docRepo, mock(AppointmentRepository.class), mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp.gmail.com");
        ReflectionTestUtils.setField(tb, "mailPort", 587);
        ReflectionTestUtils.setField(tb, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "123");
        ReflectionTestUtils.setField(tb, "twilioFrom", "+1415");

        assertThat(tb.simulatePayment(null).getStatusCode().value()).isEqualTo(200);
        assertThat(tb.simulatePayment(new PaymentTestbenchController.SimulatePaymentInput(
                null, " ", "", "", null, " ")).getStatusCode().value()).isEqualTo(200);
        assertThat(tb.simulatePayment(new PaymentTestbenchController.SimulatePaymentInput(
                75000L, "Custom Pat", "c@e.com", "+9199", "Dr. Custom", "Tomorrow 10 AM")).getStatusCode().value()).isEqualTo(200);
    }

    @Test
    void emailsAuditConfigsExceptionsControllersAndEntitiesCovered() throws Exception {
        // MailConfig & JwtProperties
        MailConfig mc = new MailConfig();
        ReflectionTestUtils.setField(mc, "host", "smtp.example.com");
        ReflectionTestUtils.setField(mc, "port", 587);
        ReflectionTestUtils.setField(mc, "username", "  user@example.com ");
        ReflectionTestUtils.setField(mc, "password", "abcd efgh ijkl mnop");
        JavaMailSenderImpl jms = (JavaMailSenderImpl) mc.javaMailSender();
        assertThat(jms.getUsername()).isEqualTo("user@example.com");
        assertThat(jms.getPassword()).isEqualTo("abcdefghijklmnop");

        ReflectionTestUtils.setField(mc, "username", "");
        ReflectionTestUtils.setField(mc, "password", "");
        assertThat(mc.javaMailSender()).isNotNull();

        assertThatThrownBy(() -> new JwtProperties("  ", 10, 7, "iss")).isInstanceOf(IllegalStateException.class);
        assertThatThrownBy(() -> new JwtProperties("short", 10, 7, "iss")).isInstanceOf(IllegalStateException.class);
        JwtProperties jp = new JwtProperties("01234567890123456789012345678901", 0, 0, "  ");
        assertThat(jp.accessTokenValidityMinutes()).isEqualTo(15);
        assertThat(jp.refreshTokenValidityDays()).isEqualTo(7);
        assertThat(jp.issuer()).isEqualTo("smart-healthcare");

        // AuthEmailService & QueueEmailService MimeMessage + failure paths
        JavaMailSender senderMock = mock(JavaMailSender.class);
        MimeMessage mime = new JavaMailSenderImpl().createMimeMessage();
        when(senderMock.createMimeMessage()).thenReturn(mime);
        AuthEmailService aes = new AuthEmailService();
        ReflectionTestUtils.setField(aes, "mailSender", senderMock);
        ReflectionTestUtils.setField(aes, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(aes, "mailFrom", "custom@e.com");
        ReflectionTestUtils.setField(aes, "appBaseUrl", "https://app.example/");
        ReflectionTestUtils.setField(aes, "productName", "");
        User u = User.builder().id(UUID.randomUUID()).email("to@e.com").fullName("Aarav Shah").role(Role.PATIENT).build();
        aes.sendPasswordResetEmail(u, "tok", 15);
        verify(senderMock).send(mime);

        doThrow(new RuntimeException("smtp down")).when(senderMock).send(any(MimeMessage.class));
        aes.sendPasswordResetEmail(u, "tok", 15);

        AuthEmailService aesBlankName = new AuthEmailService();
        ReflectionTestUtils.setField(aesBlankName, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(aesBlankName, "appBaseUrl", "https://app.example");
        ReflectionTestUtils.setField(aesBlankName, "productName", "PulseCare");
        aesBlankName.sendPasswordResetEmail(User.builder().id(UUID.randomUUID()).email("to@e.com").build(), "tok", 15);

        QueueEmailService qes = new QueueEmailService();
        ReflectionTestUtils.setField(qes, "mailSender", senderMock);
        ReflectionTestUtils.setField(qes, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(qes, "mailFrom", "custom@e.com");
        ReflectionTestUtils.setField(qes, "appBaseUrl", "https://app.example/");
        ReflectionTestUtils.setField(qes, "productName", "");
        qes.sendQueueAlertEmail(u, "Subj", "Head", "Body", "relative/path", "Go");
        qes.sendQueueAlertEmail(null, "S", "H", "B", null, "Go");
        qes.sendQueueAlertEmail(User.builder().email("").build(), "S", "H", "B", null, "Go");

        // NotificationAuditService
        NotificationAuditLogRepository auditRepo = mock(NotificationAuditLogRepository.class);
        when(auditRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(auditRepo.findByOrderIdOrderByCreatedAtAsc("ord1")).thenReturn(List.of());
        when(auditRepo.findTop100ByOrderByCreatedAtDesc()).thenReturn(List.of());
        NotificationAuditService auditSvc = new NotificationAuditService(auditRepo);
        assertThat(auditSvc.recordLog("ord1", UUID.randomUUID(), NotificationAuditLog.Channel.EMAIL, "u@e.com",
                NotificationAuditLog.Status.DELIVERED, null).getCompletedAt()).isNotNull();
        assertThat(auditSvc.recordLog("ord1", UUID.randomUUID(), NotificationAuditLog.Channel.EMAIL, "u@e.com",
                NotificationAuditLog.Status.FAILED, "err").getCompletedAt()).isNull();
        assertThat(auditSvc.getLogsForOrder("ord1")).isEmpty();
        assertThat(auditSvc.getRecentLogs()).isEmpty();

        // AuthRateLimitService in-memory fallback & reset
        AuthRateLimitService limiter = new AuthRateLimitService();
        ReflectionTestUtils.setField(limiter, "loginMaxFailedAttempts", 5);
        ReflectionTestUtils.setField(limiter, "loginLockoutMinutes", 15);
        ReflectionTestUtils.setField(limiter, "loginIpMaxAttempts", 30);
        ReflectionTestUtils.setField(limiter, "loginIpWindowMinutes", 15);
        limiter.recordLoginFailure("x@e.com");
        limiter.checkLoginAllowed("x@e.com", "127.0.0.1");
        limiter.recordLoginSuccess("x@e.com");
        limiter.clearAll();

        // GlobalExceptionHandler & ResourceNotFoundException
        GlobalExceptionHandler geh = new GlobalExceptionHandler();
        MockHttpServletRequest req = new MockHttpServletRequest("GET", "/api/test");
        assertThat(geh.handleNotFound(new ResourceNotFoundException("Missing resource"), req).getStatusCode().value()).isEqualTo(404);
        assertThat(geh.handleNoRoute(new NoResourceFoundException(org.springframework.http.HttpMethod.GET, "/missing"), req).getStatusCode().value()).isEqualTo(404);
        assertThat(geh.handleIllegalArgument(new IllegalArgumentException("bad arg"), req).getStatusCode().value()).isEqualTo(400);
        assertThat(geh.handleInvalidJwt(new JwtService.InvalidTokenException("bad jwt", null), req).getStatusCode().value()).isEqualTo(401);
        assertThat(geh.handleUploadTooLarge(new MaxUploadSizeExceededException(-1), req).getStatusCode().value()).isEqualTo(413);
        assertThat(geh.handleUploadTooLarge(new MaxUploadSizeExceededException(5 * 1024 * 1024), req).getStatusCode().value()).isEqualTo(413);
        assertThat(geh.handleUnexpected(new RuntimeException("boom"), req).getStatusCode().value()).isEqualTo(500);

        // ComplianceController & ConsultationController
        ComplianceService compSvc = mock(ComplianceService.class);
        UUID uid = UUID.randomUUID();
        AppUserPrincipal principal = new AppUserPrincipal(uid, "u@e.com", "h", "PATIENT", true);
        when(compSvc.exportUserData(uid)).thenReturn(new DataExportResponse(
                uid, "u@e.com", "Pat", null, null, null, Map.of(), Map.of(), null, null,
                List.of(), List.of(), List.of(), List.of(), List.of(), List.of()));
        ComplianceController compCtrl = new ComplianceController(compSvc);
        assertThat(compCtrl.exportMyData(principal).getStatusCode().value()).isEqualTo(200);
        assertThat(compCtrl.deleteMyAccount(principal).data()).contains("deleted");
        verify(compSvc).deleteAccount(uid);

        ConsultationService csMock = mock(ConsultationService.class);
        ConsultationSessionResponse sessResp = new ConsultationSessionResponse(
                UUID.randomUUID(), uid, "rm", ConsultationSessionStatus.WAITING, true, "ok",
                OffsetDateTime.now(), "Dr", "Pat", null, null, null, null, null, null, null, null, null, null);
        when(csMock.getOrCreateSession(uid, uid)).thenReturn(sessResp);
        when(csMock.endConsultation(any(), any(), any())).thenReturn(sessResp);
        ConsultationController cc = new ConsultationController(csMock);
        assertThat(cc.getSession(principal, uid).data()).isEqualTo(sessResp);
        assertThat(cc.endSession(principal, uid, new ConsultationEndRequest("t", "d", "o", "a", "f")).success()).isTrue();
        assertThat(cc.postSignal(principal, uid, null).success()).isTrue();
        assertThat(cc.postSignal(principal, uid, new ConsultationSignalMessage("CHAT", uid, "PATIENT", "{}", 1L)).success()).isTrue();
        assertThat(cc.pollSignals(principal, uid, 0L).success()).isTrue();
        assertThat(cc.getDialogueHistory(principal, uid).success()).isTrue();

        // RefundTier, AdminStats legacy ctor, CartItemResponse, Entities, PDF error catch
        for (RefundTier tier : RefundTier.values()) {
            assertThat(tier.getPercentage()).isGreaterThanOrEqualTo(0);
            assertThat(tier.getDescription()).isNotBlank();
        }
        assertThat(new AdminOverviewResponse.AdminStats(1, 1, 0, 0, 2, 3, 1, 1, 1, 100L, 0L, 1).suspendedDoctors()).isEqualTo(0L);

        Medicine zeroDiscMed = Medicine.builder().id(UUID.randomUUID()).name("M").pricePaise(1000L).discountedPricePaise(0L).stockQuantity(5).build();
        assertThat(CartItemResponse.from(PharmacyCartItem.builder().medicine(zeroDiscMed).quantity(2).build()).effectivePricePaise()).isEqualTo(1000L);

        MedicineCategory cat = MedicineCategory.builder().name("C").slug("c").build();
        ReflectionTestUtils.invokeMethod(cat, "onCreate");
        ReflectionTestUtils.invokeMethod(cat, "onUpdate");
        PharmacyCart cart = PharmacyCart.builder().userId(uid).build();
        ReflectionTestUtils.invokeMethod(cart, "onCreate");
        ReflectionTestUtils.invokeMethod(cart, "onUpdate");
        QueueAuditEvent qae = QueueAuditEvent.builder().appointmentId(uid).doctorId(uid).eventType("EV").build();
        ReflectionTestUtils.invokeMethod(qae, "create");
        EarlyConsultationInvitation eci = EarlyConsultationInvitation.builder().appointmentId(uid).doctorId(uid).patientId(uid).createdByUserId(uid).build();
        ReflectionTestUtils.invokeMethod(eci, "create");
        ReflectionTestUtils.invokeMethod(eci, "update");

        PdfReceiptGeneratorService pdfGen = new PdfReceiptGeneratorService();
        assertThatThrownBy(() -> pdfGen.generateReceiptPdf(null)).isInstanceOf(RuntimeException.class);
        PharmacyInvoicePdfService invGen = new PharmacyInvoicePdfService();
        assertThatThrownBy(() -> invGen.generateInvoicePdf(null)).isInstanceOf(RuntimeException.class);

        // RefundService preview branches (wrong patient, cancelled/completed status flags, missing doctor)
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentService paySvc = mock(PaymentService.class);
        UUID patId = UUID.randomUUID();
        RefundService refSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refRepo,
                mock(NotificationAuditServiceI.class), paySvc);
        Appointment doneAppt = Appointment.builder().id(uid).patientId(patId).status(AppointmentStatus.COMPLETED).slotId(UUID.randomUUID()).build();
        when(apptRepo.findById(uid)).thenReturn(Optional.of(doneAppt));
        when(slotRepo.findById(any())).thenReturn(Optional.of(DoctorSlot.builder().slotAt(OffsetDateTime.now().plusHours(48)).build()));
        assertThatThrownBy(() -> refSvc.getRefundPreview(uid, UUID.randomUUID(), null)).isInstanceOf(BusinessRuleException.class);
        var prev = refSvc.getRefundPreview(uid, patId, null);
        assertThat(prev.canCancel()).isFalse();
        assertThat(prev.doctorName()).isEqualTo("PulseCare Specialist");
    }
}

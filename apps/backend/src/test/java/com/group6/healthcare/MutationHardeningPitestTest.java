package com.group6.healthcare;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.clinic.dto.AppointmentResponse;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSessionResponse;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.dto.TriageRequest;
import com.group6.healthcare.clinic.dto.TriageResponse;
import com.group6.healthcare.clinic.dto.UpdatePrescriptionRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.clinic.service.FileStorageService;
import com.group6.healthcare.clinic.service.PrescriptionService;
import com.group6.healthcare.clinic.service.TriageService;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.RateLimitExceededException;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CancelAndRefundResponse;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.CreatePaymentOrderResponse;
import com.group6.healthcare.payment.dto.RefundCalculationResult;
import com.group6.healthcare.payment.dto.RefundPreviewResponse;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.NotificationAuditServiceI;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.lowagie.text.PageSize;
import com.lowagie.text.pdf.PdfReader;
import com.lowagie.text.pdf.parser.PdfTextExtractor;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.http.MediaType;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.math.BigDecimal;
import java.time.Duration;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class MutationHardeningPitestTest {

    @Test
    void authEmailServiceKillsMimeContentAndFallbackMutants() throws Exception {
        AuthEmailService svc = new AuthEmailService();
        ReflectionTestUtils.setField(svc, "appBaseUrl", "https://pulsecare.test/");
        ReflectionTestUtils.setField(svc, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(svc, "productName", "PulseCare");

        JavaMailSender sender = mock(JavaMailSender.class);
        JavaMailSenderImpl factory = new JavaMailSenderImpl();
        List<MimeMessage> sentMessages = new ArrayList<>();
        when(sender.createMimeMessage()).thenAnswer(inv -> {
            MimeMessage mm = factory.createMimeMessage();
            sentMessages.add(mm);
            return mm;
        });

        User u = User.builder().id(UUID.randomUUID()).email("u@example.com").fullName("Aarav Patel").build();

        // mailSender == null -> no send
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        svc.sendPasswordResetEmail(u, "tok+1", 30);
        svc.sendPasswordResetOtpEmail(u, "654321", 10);
        assertThat(sentMessages).isEmpty();

        // mailUsername null/blank -> no send
        ReflectionTestUtils.setField(svc, "mailSender", sender);
        ReflectionTestUtils.setField(svc, "mailUsername", (Object) null);
        svc.sendPasswordResetEmail(u, "tok+1", 30);
        svc.sendPasswordResetOtpEmail(u, "654321", 10);
        verify(sender, never()).send(any(MimeMessage.class));

        ReflectionTestUtils.setField(svc, "mailUsername", "   ");
        svc.sendPasswordResetEmail(u, "tok+1", 30);
        svc.sendPasswordResetOtpEmail(u, "654321", 10);
        verify(sender, never()).send(any(MimeMessage.class));

        // Send reset link with default mailFrom -> uses mailUsername, trailing slash stripped
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        svc.sendPasswordResetEmail(u, "tok+1", 30);
        MimeMessage linkMsg = sentMessages.get(0);
        assertThat(linkMsg.getFrom()[0].toString()).contains("bot@pulsecare.app").contains("PulseCare");
        assertThat(linkMsg.getAllRecipients()[0].toString()).isEqualTo("u@example.com");
        assertThat(linkMsg.getSubject()).isEqualTo("Reset your PulseCare password");
        String linkBody = linkMsg.getContent().toString();
        assertThat(linkBody)
                .contains("Hi Aarav")
                .contains("next 30 minutes")
                .contains("https://pulsecare.test/auth/reset-password?token=tok%2B1");

        // Send OTP email with custom mailFrom, appBaseUrl without trailing slash, null fullName
        ReflectionTestUtils.setField(svc, "appBaseUrl", "https://pulsecare.test");
        ReflectionTestUtils.setField(svc, "mailFrom", "support@pulsecare.test");
        User anon = User.builder().id(UUID.randomUUID()).email("anon@example.com").fullName(null).build();
        svc.sendPasswordResetOtpEmail(anon, "998877", 15);
        MimeMessage otpMsg = sentMessages.get(1);
        assertThat(otpMsg.getFrom()[0].toString()).contains("support@pulsecare.test");
        assertThat(otpMsg.getAllRecipients()[0].toString()).isEqualTo("anon@example.com");
        assertThat(otpMsg.getSubject()).isEqualTo("Your PulseCare password reset OTP");
        String otpBody = otpMsg.getContent().toString();
        assertThat(otpBody)
                .contains("Hi there")
                .contains("expires in 15 minutes")
                .contains("998877");

        // Reset email with null fullName + send throwing exception swallowed
        doThrow(new RuntimeException("SMTP failure")).when(sender).send(any(MimeMessage.class));
        svc.sendPasswordResetEmail(anon, "tok2", 20);
        svc.sendPasswordResetOtpEmail(u, "112233", 5);
        assertThat(sentMessages).hasSize(4);
        assertThat(sentMessages.get(2).getContent().toString()).contains("Hi there");
    }

    @Test
    void pdfReceiptGeneratorKillsTextAndNullDefaultMutants() throws Exception {
        PdfReceiptGeneratorService svc = new PdfReceiptGeneratorService();
        Instant fixed = Instant.parse("2026-12-02T10:30:00Z");
        PaymentSuccessEvent event = new PaymentSuccessEvent(
                UUID.randomUUID(),
                "patient.test@pulsecare.com",
                "Rahul Sharma",
                "Dr. Ananya Roy (Cardiology)",
                50000L,
                "INR",
                "pay_test123456789",
                "order_test987654321",
                fixed,
                "+919876543210",
                "Tomorrow 10:30 AM"
        );

        byte[] pdfBytes = svc.generateReceiptPdf(event);
        try (PdfReader reader = new PdfReader(pdfBytes)) {
            assertThat(reader.getNumberOfPages()).isEqualTo(1);
            assertThat(reader.getPageSize(1).getWidth()).isEqualTo(PageSize.A4.getWidth());
            assertThat(reader.getPageContent(1).length).isGreaterThan(500);
            String text = new PdfTextExtractor(reader).getTextFromPage(1);
            assertThat(text)
                    .contains("PULSECARE HEALTH SYSTEMS")
                    .contains("INV-test987654321")
                    .contains("PAID & VERIFIED")
                    .contains("Rs. 500.00")
                    .contains("Rahul Sharma")
                    .contains("patient.test@pulsecare.com")
                    .contains("+919876543210")
                    .contains("Dr. Ananya Roy (Cardiology)")
                    .contains("Tomorrow 10:30 AM")
                    .contains("pay_test123456789")
                    .contains("order_test987654321")
                    .contains("INR")
                    .contains("02 Dec 2026");
        }

        PaymentSuccessEvent nullEvent = new PaymentSuccessEvent(
                null, null, null, null, 75000L, null, null, null, null, null, null);
        byte[] nullPdf = svc.generateReceiptPdf(nullEvent);
        try (PdfReader reader = new PdfReader(nullPdf)) {
            String text = new PdfTextExtractor(reader).getTextFromPage(1);
            assertThat(text)
                    .contains("INV-GEN")
                    .contains("Rs. 750.00")
                    .contains("Patient")
                    .contains("PulseCare Medical Specialist")
                    .contains("Today 02:00 PM")
                    .contains("N/A")
                    .contains("INR");
        }
    }

    @Test
    void triageServiceKillsBoundaryAndFallbackMutants() throws Exception {
        TriageAssessmentRepository repo = mock(TriageAssessmentRepository.class);
        when(repo.save(any(TriageAssessment.class))).thenAnswer(inv -> {
            TriageAssessment e = inv.getArgument(0);
            if (e.getId() == null) e.setId(UUID.randomUUID());
            if (e.getCreatedAt() == null) e.setCreatedAt(OffsetDateTime.now());
            return e;
        });

        TriageService svc = new TriageService(repo, new ObjectMapper());
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "   ");

        // painLevel = 7 (below 8 -> URGENT, NOT EMERGENCY; no Severe pain red flag)
        TriageResponse pain7 = svc.assess(UUID.randomUUID(),
                new TriageRequest("Pain 7", List.of("ache"), 1, 7, false, false, false));
        assertThat(pain7.urgency()).isEqualTo(Urgency.URGENT);
        assertThat(pain7.redFlags()).isEmpty();
        assertThat(pain7.confidence()).isEqualByComparingTo("0.70");
        assertThat(pain7.rationale()).contains("same-day clinical assessment");
        assertThat(pain7.recommendedActions()).contains("Book a same-day appointment with a doctor.");

        // painLevel = 4, durationDays = 2, no flags -> ROUTINE
        TriageResponse pain4 = svc.assess(UUID.randomUUID(),
                new TriageRequest("Mild", List.of("tired"), 2, 4, false, false, false));
        assertThat(pain4.urgency()).isEqualTo(Urgency.ROUTINE);
        assertThat(pain4.rationale()).contains("Stable clinical parameters");
        assertThat(pain4.recommendedActions()).contains("Rest, hydrate, and monitor symptoms.");

        // chestPain = true, painLevel = 2 -> redFlags only contains "Chest pain reported"
        TriageResponse chestOnly = svc.assess(UUID.randomUUID(),
                new TriageRequest("Chest", List.of("chest pain"), 1, 2, false, true, false));
        assertThat(chestOnly.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(chestOnly.redFlags()).containsExactly("Chest pain reported");
        assertThat(chestOnly.rationale()).contains("Emergency department care strongly advised");

        // AI returns ai_powered=false and non-null lists
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        ReflectionTestUtils.setField(svc, "restClient", builder.build());
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "http://ai.local");
        server.expect(requestTo("http://ai.local/triage-assess"))
                .andRespond(withSuccess("""
                        {"urgency":"URGENT","rationale":"AI check","suggested_specialty":"Neurology",
                         "red_flags":["Flag1"],"recommended_actions":["Act1"],"confidence":0.91,"ai_powered":false}
                        """, MediaType.APPLICATION_JSON));
        TriageResponse aiResp = svc.assess(UUID.randomUUID(),
                new TriageRequest("Headache", List.of("migraine"), 1, 3, false, false, false));
        assertThat(aiResp.urgency()).isEqualTo(Urgency.URGENT);
        assertThat(aiResp.aiPowered()).isFalse();
        assertThat(aiResp.rationale()).isEqualTo("AI check");
        assertThat(aiResp.redFlags()).containsExactly("Flag1");
        assertThat(aiResp.recommendedActions()).containsExactly("Act1");
        assertThat(aiResp.confidence()).isEqualByComparingTo("0.91");
        server.verify();

        // Failing mapper forces writeJson catch -> must persist "[]" (not "")
        ObjectMapper badMapper = mock(ObjectMapper.class);
        when(badMapper.writeValueAsString(any())).thenThrow(new JsonProcessingException("fail") {});
        TriageService badSvc = new TriageService(repo, badMapper);
        ReflectionTestUtils.setField(badSvc, "aiServiceUrl", "");
        badSvc.assess(UUID.randomUUID(), new TriageRequest("A", List.of("a"), 1, 1, false, false, false));
        ArgumentCaptor<TriageAssessment> cap = ArgumentCaptor.forClass(TriageAssessment.class);
        verify(repo, times(5)).save(cap.capture());
        assertThat(cap.getValue().getSymptomsJson()).isEqualTo("[]");
    }

    @Test
    void refundServiceKillsBoundariesAndMutationSideEffects() {
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PaymentOrderRepository orderRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refundRepo = mock(PaymentRefundRepository.class);
        NotificationAuditServiceI auditSvc = mock(NotificationAuditServiceI.class);
        PaymentService paySvc = mock(PaymentService.class);

        RefundService svc = new RefundService(apptRepo, slotRepo, docRepo, orderRepo, refundRepo, auditSvc, paySvc);

        UUID patId = UUID.randomUUID();
        PaymentOrder order = PaymentOrder.builder()
                .id(UUID.randomUUID())
                .patientId(patId)
                .razorpayOrderId("order_1")
                .razorpayPaymentId("pay_1")
                .amountPaise(10000L)
                .status(PaymentOrder.Status.PAID)
                .build();
        DoctorSlot futureSlot = DoctorSlot.builder()
                .id(UUID.randomUUID())
                .slotAt(OffsetDateTime.now().plusHours(15))
                .booked(true)
                .build();

        // Exact boundaries + null slot + real slot duration
        assertThat(svc.calculateRefund(futureSlot, order, 24.0).tier()).isEqualTo(RefundTier.FULL_100);
        assertThat(svc.calculateRefund(futureSlot, order, 23.99).tier()).isEqualTo(RefundTier.PARTIAL_50);
        assertThat(svc.calculateRefund(futureSlot, order, 12.0).tier()).isEqualTo(RefundTier.PARTIAL_50);
        assertThat(svc.calculateRefund(futureSlot, order, 11.99).tier()).isEqualTo(RefundTier.PARTIAL_25);
        assertThat(svc.calculateRefund(futureSlot, order, 6.0).tier()).isEqualTo(RefundTier.PARTIAL_25);
        assertThat(svc.calculateRefund(futureSlot, order, 5.99).tier()).isEqualTo(RefundTier.NO_REFUND_0);
        RefundCalculationResult neg = svc.calculateRefund(futureSlot, order, -5.0);
        assertThat(neg.hoursRemaining()).isEqualTo(0.0);
        assertThat(neg.tier()).isEqualTo(RefundTier.NO_REFUND_0);

        RefundCalculationResult realDuration = svc.calculateRefund(futureSlot, order, null);
        assertThat(realDuration.tier()).isEqualTo(RefundTier.PARTIAL_50);
        assertThat(realDuration.hoursRemaining()).isGreaterThan(14.0);

        RefundCalculationResult nullSlot = svc.calculateRefund(null, order, null);
        assertThat(nullSlot.hoursRemaining()).isEqualTo(0.0);
        assertThat(nullSlot.tier()).isEqualTo(RefundTier.NO_REFUND_0);

        // Preview includes doctor name and canCancel=false when completed
        UUID docId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        Appointment appt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(futureSlot.getId())
                .status(AppointmentStatus.BOOKED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findById(futureSlot.getId())).thenReturn(Optional.of(futureSlot));
        when(orderRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(order));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).fullName("Dr. Sen").specialty("Cardiology").build()));

        RefundPreviewResponse prev = svc.getRefundPreview(apptId, patId, null);
        assertThat(prev.doctorName()).isEqualTo("Dr. Dr. Sen (Cardiology)");
        assertThat(prev.canCancel()).isTrue();
        assertThat(prev.simulatedNotice()).isNull();

        // Wrong patient / completed / cancelled errors
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, UUID.randomUUID(), null))
                .isInstanceOf(BusinessRuleException.class);
        appt.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, patId, null))
                .isInstanceOf(BusinessRuleException.class);
        appt.setStatus(AppointmentStatus.CANCELLED);
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, patId, null))
                .isInstanceOf(BusinessRuleException.class);

        // Process partial refund (50%) and assert ALL mutated fields
        appt.setStatus(AppointmentStatus.BOOKED);
        CancelAndRefundResponse resp = svc.processCancelAndRefund(
                apptId, patId, new CancelAndRefundRequest("Busy", 15.0));
        assertThat(resp.refundAmountPaise()).isEqualTo(5000L);
        assertThat(resp.retentionAmountPaise()).isEqualTo(5000L);
        assertThat(resp.refundStatus()).isEqualTo("PROCESSED");
        assertThat(resp.policyMessage()).contains("50% refund");
        assertThat(appt.getCancellationReason()).isEqualTo("Busy");
        assertThat(appt.getRefundPercentage()).isEqualTo(50);
        assertThat(appt.getRefundAmountPaise()).isEqualTo(5000L);
        assertThat(order.getRefundAmountPaise()).isEqualTo(5000L);
        assertThat(order.getRefundPercentage()).isEqualTo(50);
        assertThat(order.getRefundStatus()).isEqualTo("PROCESSED");
        assertThat(order.getRefundReason()).contains("50% refund");
        assertThat(order.getRefundId()).startsWith("rfnd_sim_");
        assertThat(order.getRefundedAt()).isNotNull();

        ArgumentCaptor<PaymentRefund> refCap = ArgumentCaptor.forClass(PaymentRefund.class);
        verify(refundRepo).save(refCap.capture());
        assertThat(refCap.getValue().getRetentionAmountPaise()).isEqualTo(5000L);
        assertThat(refCap.getValue().getHoursBeforeSlot()).isEqualByComparingTo("15.00");
        verify(auditSvc).recordLog(eq("order_1"), eq(apptId), eq(NotificationAuditLog.Channel.REFUND),
                anyString(), eq(NotificationAuditLog.Status.PROCESSED), anyString());

        // Under 6h -> NO_REFUND on order & refund record
        appt.setStatus(AppointmentStatus.BOOKED);
        order.setStatus(PaymentOrder.Status.PAID);
        CancelAndRefundResponse zeroResp = svc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest(null, 2.0));
        assertThat(zeroResp.refundAmountPaise()).isEqualTo(0L);
        assertThat(zeroResp.refundStatus()).isEqualTo("NON_REFUNDABLE");
        assertThat(order.getRefundStatus()).isEqualTo("NON_REFUNDABLE");
        assertThat(order.getRefundReason()).contains("non-refundable");

        PaymentRefund existingRefund = PaymentRefund.builder().id(UUID.randomUUID()).appointmentId(apptId).build();
        when(refundRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(existingRefund));
        assertThat(svc.getRefundDetails(apptId)).contains(existingRefund);
    }

    @Test
    void authRateLimitAndPasswordResetKillTimerAndRedisMutants() {
        AuthRateLimitService rl = new AuthRateLimitService();
        ReflectionTestUtils.setField(rl, "loginMaxFailedAttempts", 2);
        ReflectionTestUtils.setField(rl, "loginLockoutMinutes", 1);
        ReflectionTestUtils.setField(rl, "loginIpMaxAttempts", 50);
        ReflectionTestUtils.setField(rl, "loginIpWindowMinutes", 1);
        ReflectionTestUtils.setField(rl, "resetMaxPerEmail", 2);
        ReflectionTestUtils.setField(rl, "resetMaxPerIp", 2);
        ReflectionTestUtils.setField(rl, "resetWindowMinutes", 2);

        rl.recordLoginFailure(null);
        rl.recordLoginFailure("   ");
        rl.recordLoginSuccess("   ");

        rl.recordLoginFailure("lock@example.com");
        rl.recordLoginFailure("lock@example.com");
        assertThatThrownBy(() -> rl.checkLoginAllowed("lock@example.com", "1.2.3.4"))
                .isInstanceOf(RateLimitExceededException.class)
                .hasMessageContaining("seconds");

        rl.recordLoginSuccess("lock@example.com");
        rl.checkLoginAllowed("lock@example.com", "1.2.3.4");

        // Redis increment expire behavior + clearAll
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        when(ops.increment(anyString())).thenReturn(1L, 2L);
        when(redis.getExpire(anyString())).thenReturn(120L);
        when(redis.keys("auth:rl:*")).thenReturn(Set.of("auth:rl:a"));
        ReflectionTestUtils.setField(rl, "redisTemplate", redis);

        rl.recordLoginFailure("r@example.com");
        rl.recordLoginFailure("r@example.com");
        verify(redis, times(1)).expire(eq("auth:rl:login:email:r@example.com"), eq(Duration.ofMinutes(1)));
        rl.clearAll();
        verify(redis).delete(Set.of("auth:rl:a"));

        // PasswordResetService malformed Redis OTP + disabled user + deleteOtp on confirm/instant
        PasswordResetTokenRepository tokRepo = mock(PasswordResetTokenRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        RefreshTokenRepository refRepo = mock(RefreshTokenRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        AuthEmailService emailSvc = mock(AuthEmailService.class);
        PasswordResetService prs = new PasswordResetService(userRepo, tokRepo, refRepo, encoder, emailSvc);
        ReflectionTestUtils.setField(prs, "otpValidityMinutes", 10);
        ReflectionTestUtils.setField(prs, "otpMaxAttempts", 3);
        ReflectionTestUtils.setField(prs, "instantResetEnabled", true);

        User disabled = User.builder().id(UUID.randomUUID()).email("off@example.com").enabled(false).build();
        when(userRepo.findByEmailIgnoreCase("off@example.com")).thenReturn(Optional.of(disabled));
        prs.requestReset("off@example.com");
        prs.requestOtpReset("off@example.com");
        verify(emailSvc, never()).sendPasswordResetEmail(any(), any(), any(Integer.class));
        verify(emailSvc, never()).sendPasswordResetOtpEmail(any(), any(), any(Integer.class));

        assertThatThrownBy(() -> prs.verifyOtp(" ", "123456")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prs.confirmOtpReset("a@b.com", " ", "Pass@123")).isInstanceOf(BusinessRuleException.class);

        ReflectionTestUtils.setField(prs, "redisTemplate", redis);
        when(ops.get("auth:pwd-otp:bad@example.com")).thenReturn("nocolon", ":0", "abc:");
        assertThatThrownBy(() -> prs.verifyOtp("bad@example.com", "111111")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prs.verifyOtp("bad@example.com", "111111")).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> prs.verifyOtp("bad@example.com", "111111")).isInstanceOf(BusinessRuleException.class);
        verify(redis, times(3)).delete("auth:pwd-otp:bad@example.com");

        // Confirm reset sets usedAt and deletes OTP
        UUID uid = UUID.randomUUID();
        User active = User.builder().id(uid).email("ok@example.com").enabled(true).role(Role.PATIENT).build();
        PasswordResetToken prt = PasswordResetToken.builder()
                .id(UUID.randomUUID()).userId(uid).tokenHash("h").expiresAt(OffsetDateTime.now().plusMinutes(10)).build();
        when(tokRepo.findByTokenHash(anyString())).thenReturn(Optional.of(prt));
        when(userRepo.findById(uid)).thenReturn(Optional.of(active));
        when(encoder.encode("NewPass@1")).thenReturn("ENC");
        prs.confirmReset("rawtok", "NewPass@1");
        assertThat(prt.getUsedAt()).isNotNull();
        verify(redis).delete("auth:pwd-otp:ok@example.com");
    }

    @Test
    void prescriptionAndPaymentServiceKillRemainingMutants() {
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);

        PrescriptionService rxSvc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID rxId = UUID.randomUUID();
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. Rao").registrationNumber("REG-1").build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").build()));

        Prescription draft = Prescription.builder()
                .id(rxId).appointmentId(apptId).patientId(patId).doctorId(docId)
                .status(PrescriptionStatus.DRAFT).createdAt(OffsetDateTime.now()).build();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(draft));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(rxId)).thenReturn(List.of(
                PrescriptionItem.builder().id(UUID.randomUUID()).prescriptionId(rxId).drugName("D1")
                        .dose("5mg").frequency("OD").duration("5d").position(0).build()
        ));

        UpdatePrescriptionRequest upd = new UpdatePrescriptionRequest("Notes", 7, "Visit again",
                List.of(new PrescriptionItemDto(null, "D1", "5mg", "OD", "5d", "Water", List.of(MealTiming.BEFORE_BREAKFAST))));
        PrescriptionResponse updated = rxSvc.updateDraft(docUserId, rxId, upd);
        assertThat(updated.followUpAfterDays()).isEqualTo(7);
        assertThat(updated.followUpNotes()).isEqualTo("Visit again");

        PrescriptionResponse deleted = rxSvc.delete(docUserId, rxId);
        assertThat(deleted.id()).isEqualTo(rxId);
        verify(itemRepo, times(2)).deleteByPrescriptionId(rxId);
        verify(rxRepo).delete(draft);

        // PaymentService createOrder & getReceiptPdfByAppointmentId
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PdfReceiptGeneratorService pdfSvc = new PdfReceiptGeneratorService();
        PaymentReceiptEmailService mailSvc = mock(PaymentReceiptEmailService.class);
        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, mailSvc);
        ReflectionTestUtils.setField(paySvc, "appointmentRepository", apptRepo);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        ReflectionTestUtils.setField(paySvc, "slotRepository", slotRepo);
        paySvc.setCredentials("rzp_test_key", "secret1234567890abcdef");

        when(docRepo.findById(docId)).thenReturn(Optional.of(
                Doctor.builder().id(docId).fullName("Ananya Roy").specialty("Cardiology").build()));
        when(userRepo.findById(patId)).thenReturn(Optional.of(
                User.builder().id(patId).fullName("Asha").email("asha@test.com").phone("+919800000001").build()));
        when(poRepo.save(any(PaymentOrder.class))).thenAnswer(inv -> {
            PaymentOrder p = inv.getArgument(0);
            p.setId(UUID.randomUUID());
            return p;
        });

        CreatePaymentOrderResponse ord = paySvc.createOrder(
                new CreatePaymentOrderRequest(60000L, null, null, null, docId, null), patId);
        assertThat(ord.keyId()).isEqualTo("rzp_test_key");
        assertThat(ord.amountPaise()).isEqualTo(60000L);

        PaymentService.OrderSnapshot snap = paySvc.resolveSnapshot(
                PaymentOrder.builder().razorpayOrderId(ord.razorpayOrderId()).build());
        assertThat(snap.patientName()).isEqualTo("Asha");
        assertThat(snap.doctorName()).isEqualTo("Dr. Ananya Roy (Cardiology)");
        assertThat(snap.slotTime()).isEqualTo("Today 02:00 PM");

        // Fallback getReceiptPdfByAppointmentId when no PaymentOrder exists
        UUID slotId = UUID.randomUUID();
        when(poRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(
                Appointment.builder().id(apptId).doctorId(docId).patientId(patId).slotId(slotId)
                        .createdAt(OffsetDateTime.now()).build()));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(slotId).slotAt(OffsetDateTime.parse("2026-12-05T10:00:00Z")).build()));

        byte[] fallbackPdf = paySvc.getReceiptPdfByAppointmentId(apptId);
        assertThat(fallbackPdf.length).isGreaterThan(1000);
    }

    @Test
    void appointmentAndConsultationServicesKillResponseAndSummaryMutants() {
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        FileStorageService fsSvc = mock(FileStorageService.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        UserNotificationService notifSvc = mock(UserNotificationService.class);

        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsSvc);
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", sessRepo);
        ReflectionTestUtils.setField(apptSvc, "earlyConsultationInvitationRepository", invRepo);
        ReflectionTestUtils.setField(apptSvc, "notificationService", notifSvc);

        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID invId = UUID.randomUUID();

        Doctor doc = Doctor.builder()
                .id(docId).userId(docUserId).fullName("Dr. Meera").specialty("Neurology")
                .hospital("PulseCare Main").avatarUrl("https://img/doc.png").build();
        DoctorSlot slot = DoctorSlot.builder()
                .id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).booked(true).build();
        User pat = User.builder().id(patId).fullName("Kiran").build();

        Appointment appt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE).queueStatus(QueueStatus.SCHEDULED)
                .earlyInvitationStatus(EarlyInvitationStatus.PENDING)
                .chiefComplaint("Migraine").build();

        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(slotRepo.findAllById(any())).thenReturn(List.of(slot));
        when(userRepo.findById(patId)).thenReturn(Optional.of(pat));
        when(userRepo.findAllById(any())).thenReturn(List.of(pat));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(appt));
        when(fsSvc.getAttachmentsForAppointment(apptId)).thenReturn(List.of());
        when(invRepo.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING))
                .thenReturn(Optional.of(EarlyConsultationInvitation.builder().id(invId).appointmentId(apptId).build()));

        // Verify hydrate/toResponse computed window + CHECK_IN_OPEN + pendingInvitationId
        List<AppointmentResponse> list = apptSvc.listForPatient(patId);
        assertThat(list).hasSize(1);
        AppointmentResponse r = list.get(0);
        assertThat(r.patientName()).isEqualTo("Kiran");
        assertThat(r.doctorName()).isEqualTo("Dr. Meera");
        assertThat(r.doctorSpecialty()).isEqualTo("Neurology");
        assertThat(r.doctorHospital()).isEqualTo("PulseCare Main");
        assertThat(r.doctorAvatarUrl()).isEqualTo("https://img/doc.png");
        assertThat(r.queueStatus()).isEqualTo(QueueStatus.CHECK_IN_OPEN);
        assertThat(r.eligibleForWaitingRoom()).isTrue();
        assertThat(r.pendingInvitationId()).isEqualTo(invId);
        assertThat(r.windowStart()).isEqualTo(slot.getSlotAt());
        assertThat(r.windowEnd()).isEqualTo(slot.getSlotAt().plusHours(1));

        // doctorAction ACCEPT + START + OVERRIDE_URGENCY + COMPLETE closing video session
        AppointmentResponse accepted = apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.ACCEPT, null, null, "Ready"));
        assertThat(accepted.status()).isEqualTo(AppointmentStatus.CONFIRMED);
        assertThat(accepted.notes()).contains("[ACCEPT] Ready");
        verify(notifSvc).notifyOnce(eq(patId), eq(NotificationType.APPOINTMENT_UPDATE),
                eq("Appointment confirmed"), eq("Dr. Meera confirmed your consultation."),
                eq("/appointments"), eq(apptId + ":CONFIRMED"));

        AppointmentResponse overridden = apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.EMERGENCY, "Red flag", null));
        assertThat(overridden.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(overridden.notes()).startsWith("[OVERRIDE ROUTINE→EMERGENCY by Dr. Meera] Red flag");

        ConsultationSession openSess = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("room-1")
                .status(ConsultationSessionStatus.IN_PROGRESS).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(openSess));
        AppointmentResponse completed = apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "Hydrate well"));
        assertThat(completed.status()).isEqualTo(AppointmentStatus.COMPLETED);
        assertThat(completed.queueStatus()).isEqualTo(QueueStatus.COMPLETED);
        assertThat(completed.eligibleForWaitingRoom()).isFalse();
        assertThat(openSess.getStatus()).isEqualTo(ConsultationSessionStatus.COMPLETED);
        assertThat(openSess.getSummaryChiefComplaint()).isEqualTo("Migraine");
        assertThat(openSess.getSummaryDoctorAdvice()).isEqualTo("Hydrate well");
        verify(sessRepo).save(openSess);

        // ConsultationService deterministic summary + dialogue condensing + push/pollSignals
        ConsultationService consSvc = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        ReflectionTestUtils.setField(consSvc, "aiServiceUrl", "");
        appt.setStatus(AppointmentStatus.CONFIRMED);
        openSess.setStatus(ConsultationSessionStatus.IN_PROGRESS);
        openSess.setSummaryChiefComplaint(null);
        openSess.setSummaryDoctorAdvice(null);

        String longUtterance = "A".repeat(155);
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "hello", 10L)); // filler skipped
        long ts0 = consSvc.pollSignals(apptId, docUserId, 0L).get(0).timestamp();
        while (System.currentTimeMillis() <= ts0) {
            Thread.onSpinWait();
        }
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "Severe throbbing headache since morning", 20L));
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "Severe throbbing headache since morning", 30L)); // dup skipped
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", longUtterance, 40L));
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "Point three", 50L));
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", "Point four", 60L));
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "Point five should cap at 4", 70L));

        List<ConsultationSignalMessage> docPolled = consSvc.pollSignals(apptId, docUserId, 0L);
        assertThat(docPolled).hasSize(5);

        ConsultationSessionResponse endResp = consSvc.endConsultation(
                apptId, docUserId,
                new ConsultationEndRequest(null, "Rest", "BP 120/80", "Paracetamol", "Review in 3 days"));
        assertThat(endResp.status()).isEqualTo(ConsultationSessionStatus.COMPLETED);
        assertThat(endResp.summaryObservations()).isEqualTo("BP 120/80");
        assertThat(endResp.summaryDoctorAdvice()).isEqualTo("Rest");
        assertThat(endResp.summaryPrescribedActions()).isEqualTo("Paracetamol");
        assertThat(endResp.summaryFollowUp()).isEqualTo("Review in 3 days");
        assertThat(endResp.summaryCommunication())
                .contains("Video telehealth consultation conducted between Kiran and Dr. Dr. Meera regarding 'Migraine'.")
                .contains("Recorded observations: BP 120/80")
                .contains("Clinician advice: Rest")
                .contains("Prescribed actions: Paracetamol")
                .contains("Follow-up plan: Review in 3 days")
                .contains("Key Takeaways:")
                .contains("...")
                .doesNotContain("Point five should cap at 4");
        assertThat(endResp.endedAt()).isNotNull();

        // pollSignals boundary: exact timestamp excluded (strict >), timestamp - 1 included
        long firstTs = docPolled.get(0).timestamp();
        assertThat(consSvc.pollSignals(apptId, docUserId, firstTs)).hasSize(4);
        assertThat(consSvc.pollSignals(apptId, docUserId, firstTs - 1)).hasSize(5);

        // Deterministic summary with null/blank optional sections (kills EQUAL_IF on summary builder)
        UUID apptId2 = UUID.randomUUID();
        Appointment appt2 = Appointment.builder()
                .id(apptId2).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE).chiefComplaint("Checkup").build();
        ConsultationSession sess2 = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId2).roomId("room-2")
                .status(ConsultationSessionStatus.IN_PROGRESS).build();
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(appt2));
        when(sessRepo.findByAppointmentId(apptId2)).thenReturn(Optional.of(sess2));
        ConsultationSessionResponse endEmpty = consSvc.endConsultation(
                apptId2, docUserId, new ConsultationEndRequest(null, "  ", "", null, "   "));
        assertThat(endEmpty.summaryCommunication())
                .doesNotContain("Recorded observations:")
                .doesNotContain("Clinician advice:")
                .doesNotContain("Prescribed actions:")
                .doesNotContain("Follow-up plan:");

        // Cancel & follow-up slot/state assertions on AppointmentService
        appt.setStatus(AppointmentStatus.BOOKED);
        appt.setQueueStatus(QueueStatus.CHECK_IN_OPEN);
        appt.setEligibleForWaitingRoom(true);
        slot.setBooked(true);
        AppointmentResponse cancelledResp = apptSvc.cancel(patId, apptId);
        assertThat(cancelledResp.status()).isEqualTo(AppointmentStatus.CANCELLED);
        assertThat(cancelledResp.queueStatus()).isEqualTo(QueueStatus.CANCELLED);
        assertThat(cancelledResp.eligibleForWaitingRoom()).isFalse();
        assertThat(slot.isBooked()).isFalse();
    }

    @Test
    void bookingGateAndPrescriptionOrderingAndRateLimitBoundaries() {
        // Prescription multi-item position increment 0,1,2 kills IncrementsMutator (1 -> -1)
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PrescriptionService rxSvc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);

        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID rxId = UUID.randomUUID();
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. Sen").registrationNumber("R2").build();
        Prescription draft = Prescription.builder()
                .id(rxId).appointmentId(apptId).patientId(patId).doctorId(docId)
                .status(PrescriptionStatus.DRAFT).createdAt(OffsetDateTime.now()).build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").build()));
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(draft));
        List<PrescriptionItem> savedItems = new ArrayList<>();
        org.mockito.Mockito.doAnswer(inv -> {
            savedItems.clear();
            return null;
        }).when(itemRepo).deleteByPrescriptionId(rxId);
        when(itemRepo.save(any(PrescriptionItem.class))).thenAnswer(inv -> {
            PrescriptionItem it = inv.getArgument(0);
            savedItems.add(it);
            return it;
        });
        when(itemRepo.saveAll(any())).thenAnswer(inv -> {
            List<PrescriptionItem> arg = inv.getArgument(0);
            savedItems.addAll(arg);
            return arg;
        });
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(rxId)).thenAnswer(inv -> List.copyOf(savedItems));

        PrescriptionResponse multi = rxSvc.updateDraft(docUserId, rxId, new UpdatePrescriptionRequest(
                "Take after meals", 5, "Hydrate",
                List.of(
                        new PrescriptionItemDto(null, "DrugA", "10mg", "OD", "3d", "n1", List.of()),
                        new PrescriptionItemDto(null, "DrugB", "20mg", "BD", "5d", "n2", List.of()),
                        new PrescriptionItemDto(null, "DrugC", "30mg", "TDS", "7d", "n3", List.of())
                )));
        assertThat(savedItems).extracting(PrescriptionItem::getPosition).containsExactly(0, 1, 2);
        assertThat(multi.items()).extracting(PrescriptionItemDto::drugName).containsExactly("DrugA", "DrugB", "DrugC");

        // BookingProperties requirePaidOrder gate on AppointmentService.book
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        FileStorageService fsSvc = mock(FileStorageService.class);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        com.group6.healthcare.clinic.config.BookingProperties props = new com.group6.healthcare.clinic.config.BookingProperties();
        props.setRequirePaidOrder(true);

        AppointmentService gatedSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsSvc);
        ReflectionTestUtils.setField(gatedSvc, "paymentOrderRepository", poRepo);
        ReflectionTestUtils.setField(gatedSvc, "bookingProperties", props);

        UUID slotId = UUID.randomUUID();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(4)).booked(false).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));

        assertThatThrownBy(() -> gatedSvc.book(patId,
                new com.group6.healthcare.clinic.dto.BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        UUID poId = UUID.randomUUID();
        PaymentOrder unpaid = PaymentOrder.builder().id(poId).patientId(patId).status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(unpaid));
        assertThatThrownBy(() -> gatedSvc.book(patId,
                new com.group6.healthcare.clinic.dto.BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, poId)))
                .isInstanceOf(BusinessRuleException.class);

        PaymentOrder wrongPat = PaymentOrder.builder().id(poId).patientId(UUID.randomUUID()).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(wrongPat));
        assertThatThrownBy(() -> gatedSvc.book(patId,
                new com.group6.healthcare.clinic.dto.BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, poId)))
                .isInstanceOf(BusinessRuleException.class);

        // Local rate limiter count & lockout duration (* 60 vs / 60 kills MathMutator on line 84)
        AuthRateLimitService rl = new AuthRateLimitService();
        ReflectionTestUtils.setField(rl, "loginMaxFailedAttempts", 5);
        ReflectionTestUtils.setField(rl, "loginLockoutMinutes", 15);
        ReflectionTestUtils.setField(rl, "loginIpMaxAttempts", 30);
        ReflectionTestUtils.setField(rl, "loginIpWindowMinutes", 15);
        ReflectionTestUtils.setField(rl, "resetMaxPerEmail", 3);
        ReflectionTestUtils.setField(rl, "resetMaxPerIp", 10);
        ReflectionTestUtils.setField(rl, "resetWindowMinutes", 15);
        for (int i = 0; i < 5; i++) {
            rl.checkLoginAllowed("local-count@test.com", "10.0.0.1");
            rl.recordLoginFailure("local-count@test.com");
        }
        assertThatThrownBy(() -> rl.checkLoginAllowed("local-count@test.com", "10.0.0.1"))
                .isInstanceOf(RateLimitExceededException.class)
                .satisfies(ex -> assertThat(((RateLimitExceededException) ex).getRetryAfterSeconds()).isGreaterThan(60L));
        rl.clearAll();
        rl.checkLoginAllowed("local-count@test.com", "10.0.0.1");
    }
}


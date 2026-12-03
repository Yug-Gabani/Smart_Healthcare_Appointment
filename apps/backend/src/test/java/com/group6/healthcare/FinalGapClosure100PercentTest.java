package com.group6.healthcare;

import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.config.HttpsEmailService;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Duration;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalGapClosure100PercentTest {

    @Test
    @SuppressWarnings("unchecked")
    void coversRemainingPaymentReceiptEmailServiceBranches() throws Exception {
        PaymentReceiptEmailService svc = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(svc, "pdfGeneratorService", new PdfReceiptGeneratorService());
        NotificationAuditService audit = mock(NotificationAuditService.class);
        ReflectionTestUtils.setField(svc, "auditService", audit);

        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        ReflectionTestUtils.setField(svc, "redisTemplate", redis);

        HttpsEmailService httpsEmail = mock(HttpsEmailService.class);
        when(httpsEmail.isConfigured()).thenReturn(true);
        when(httpsEmail.preferHttps()).thenReturn(false);
        when(httpsEmail.sendEmail(any(), any(), any(), any(), any(), any(), any()))
                .thenReturn("Brevo HTTPS API")
                .thenThrow(new RuntimeException("HTTPS failed"));
        ReflectionTestUtils.setField(svc, "httpsEmailService", httpsEmail);

        // 1. No SMTP + HTTPS configured -> sends via HTTPS (covers lines 305, 317-321)
        PaymentSuccessEvent evt1 = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "Dr. A", 10000L, "INR",
                "pay_https_1", "order_https_1", Instant.now(), "", "10:00");
        when(ops.setIfAbsent(anyString(), anyString(), any())).thenThrow(new RuntimeException("Redis down"));
        svc.onPaymentSuccess(evt1);

        // 2. Same paymentId again while Redis throws -> processedPayments.add returns false (covers line 110 true branch)
        svc.onPaymentSuccess(evt1);

        // 3. orderId == null and HTTPS throws -> covers isTestOrderId(null) branch at line 260
        PaymentSuccessEvent evtNullOrder = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "Dr. A", 10000L, "INR",
                "pay_https_null_order", null, Instant.now(), "", "10:00");
        assertThatThrownBy(() -> svc.onPaymentSuccess(evtNullOrder)).isInstanceOf(RuntimeException.class);

        // 4. Both SMTP and HTTPS configured with preferHttps() == true -> covers line 317 second branch
        ReflectionTestUtils.setField(svc, "mailSender", mock(org.springframework.mail.javamail.JavaMailSender.class));
        ReflectionTestUtils.setField(svc, "mailUsername", "user@pulsecare.app");
        ReflectionTestUtils.setField(svc, "mailPassword", "secret");
        when(httpsEmail.preferHttps()).thenReturn(true);
        org.mockito.Mockito.doReturn("Resend HTTPS API")
                .when(httpsEmail).sendEmail(any(), any(), any(), any(), any(), any(), any());
        PaymentSuccessEvent evtPreferHttps = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "Dr. A", 10000L, "INR",
                "pay_https_prefer", "order_https_prefer", Instant.now(), "", "10:00");
        svc.onPaymentSuccess(evtPreferHttps);
    }

    @Test
    void coversRemainingPasswordResetServiceBranches() {
        PasswordResetService svc = new PasswordResetService(
                mock(UserRepository.class),
                mock(PasswordResetTokenRepository.class),
                mock(RefreshTokenRepository.class),
                mock(PasswordEncoder.class),
                mock(AuthEmailService.class)
        );

        assertThatThrownBy(() -> svc.verifyOtp("u@e.com", null))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.confirmOtpReset("u@e.com", null, "StrongPass@1"))
                .isInstanceOf(BusinessRuleException.class);

        // Private updateOtpAttempts TTL edge branches: null, negative, zero
        ReflectionTestUtils.invokeMethod(svc, "updateOtpAttempts", "u@e.com", "hash", 1, null);
        ReflectionTestUtils.invokeMethod(svc, "updateOtpAttempts", "u@e.com", "hash", 1, Duration.ofSeconds(-5));
        ReflectionTestUtils.invokeMethod(svc, "updateOtpAttempts", "u@e.com", "hash", 1, Duration.ZERO);
    }

    @Test
    void coversRemainingDoctorServiceBranches() {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of());
        when(docRepo.searchByFilters(any(), any())).thenReturn(List.of());
        when(docRepo.searchByFiltersAndQuery(any(), any(), any())).thenReturn(List.of());

        DoctorService svc = new DoctorService(docRepo, slotRepo, winRepo);
        assertThat(svc.listDoctors(null, null, "   ")).isEmpty();
        assertThat(svc.listDoctors(null, UUID.randomUUID(), null)).isEmpty();
        assertThat(svc.listDoctors(null, null, "Cardio")).isEmpty();
        assertThat(svc.publicSearch(null, 5)).isEmpty();
        assertThat(svc.publicSearch("   ", 5)).isEmpty();
    }

    @Test
    @SuppressWarnings("unchecked")
    void coversRemainingPaymentTestbenchControllerBranches() {
        PaymentService paySvc = mock(PaymentService.class);
        when(paySvc.getRazorpayKeyId()).thenReturn("rzp_test_123");
        when(paySvc.getRazorpayKeySecret()).thenReturn("secret");

        com.group6.healthcare.payment.controller.PaymentTestbenchController ctrl =
                new com.group6.healthcare.payment.controller.PaymentTestbenchController(
                        paySvc,
                        mock(PaymentOrderRepository.class),
                        mock(UserRepository.class),
                        mock(DoctorRepository.class),
                        mock(AppointmentRepository.class),
                        mock(PrescriptionRepository.class)
                );

        // Populate @Value fields that Map.of() requires to be non-null
        ReflectionTestUtils.setField(ctrl, "metaPhoneId", "phone-id");
        ReflectionTestUtils.setField(ctrl, "twilioFrom", "whatsapp:+17372508034");
        ReflectionTestUtils.setField(ctrl, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(ctrl, "mailHost", "smtp.gmail.com");
        ReflectionTestUtils.setField(ctrl, "mailPort", 587);
        ReflectionTestUtils.setField(ctrl, "kafkaBootstrapServers", "localhost:9092");

        // Case 1: httpsEmailService present but NOT configured, mail credentials absent
        HttpsEmailService unconfigured = mock(HttpsEmailService.class);
        when(unconfigured.isConfigured()).thenReturn(false);
        ReflectionTestUtils.setField(ctrl, "httpsEmailService", unconfigured);
        Map<String, Object> body1 = ctrl.checkAllApis().getBody().data();
        Map<String, Object> mail1 = (Map<String, Object>) body1.get("gmailSmtpMailer");
        assertThat(mail1.get("configured")).isEqualTo(false);
        assertThat(mail1.get("httpsProvider")).isEqualTo("NONE");

        // Case 2: httpsEmailService configured, SMTP credentials absent
        HttpsEmailService configured = mock(HttpsEmailService.class);
        when(configured.isConfigured()).thenReturn(true);
        when(configured.getActiveProviderName()).thenReturn("Brevo HTTPS API");
        ReflectionTestUtils.setField(ctrl, "httpsEmailService", configured);
        Map<String, Object> body2 = ctrl.checkAllApis().getBody().data();
        Map<String, Object> mail2 = (Map<String, Object>) body2.get("gmailSmtpMailer");
        assertThat(mail2.get("configured")).isEqualTo(true);
        assertThat(mail2.get("httpsProvider")).isEqualTo("Brevo HTTPS API");
    }
}

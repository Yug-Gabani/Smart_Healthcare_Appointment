package com.group6.healthcare.config;

import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.clinic.service.QueueEmailService;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import com.group6.healthcare.user.entity.User;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.test.util.ReflectionTestUtils;

import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Instant;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class HttpsEmailServiceTest {

    @Test
    @SuppressWarnings("unchecked")
    void sendsViaBrevoAndFallsBackToResendOnFailure() throws Exception {
        HttpsEmailService service = new HttpsEmailService();
        assertThat(service.isConfigured()).isFalse();
        assertThat(service.preferHttps()).isFalse();
        assertThat(service.getActiveProviderName()).isEqualTo("NONE");

        assertThatThrownBy(() -> service.sendEmail("from@e.com", "PulseCare", "", "Sub", "<p>Hi</p>", null, null))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> service.sendEmail("from@e.com", "PulseCare", "to@e.com", "Sub", "<p>Hi</p>", null, null))
                .isInstanceOf(IllegalStateException.class);

        HttpClient httpClient = mock(HttpClient.class);
        ReflectionTestUtils.setField(service, "httpClient", httpClient);
        ReflectionTestUtils.setField(service, "brevoApiKey", "xkeysib-test");
        ReflectionTestUtils.setField(service, "resendApiKey", "re_test");
        ReflectionTestUtils.setField(service, "httpsFirst", true);

        assertThat(service.isConfigured()).isTrue();
        assertThat(service.preferHttps()).isTrue();
        assertThat(service.getActiveProviderName()).isEqualTo("Brevo HTTPS API");

        HttpResponse<String> okResp = mock(HttpResponse.class);
        when(okResp.statusCode()).thenReturn(201);
        when(okResp.body()).thenReturn("{\"messageId\":\"123\"}");

        HttpResponse<String> errResp = mock(HttpResponse.class);
        when(errResp.statusCode()).thenReturn(401);
        when(errResp.body()).thenReturn("unauthorized");

        when(httpClient.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(okResp)
                .thenReturn(errResp)
                .thenReturn(okResp);

        String used1 = service.sendEmail("from@e.com", "PulseCare", "to@e.com", "Sub", "<p>Hi</p>",
                "pdf".getBytes(), "receipt.pdf");
        assertThat(used1).isEqualTo("Brevo HTTPS API");

        // Second call: Brevo returns 401 -> falls back to Resend 201
        String used2 = service.sendEmail("from@e.com", "PulseCare", "to@e.com", "Sub", "<p>Hi</p>",
                "pdf".getBytes(), "receipt.pdf");
        assertThat(used2).isEqualTo("Resend HTTPS API");
    }

    @Test
    void whatsappAndSmsStillRunWhenSmtpFailsAndRecoverViaHttpsFallback() throws Exception {
        PaymentReceiptEmailService svc = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(svc, "pdfGeneratorService", new PdfReceiptGeneratorService());

        NotificationAuditService audit = mock(NotificationAuditService.class);
        WhatsAppNotificationService wa = mock(WhatsAppNotificationService.class);
        JavaMailSender mailSender = mock(JavaMailSender.class);
        when(mailSender.createMimeMessage()).thenReturn(mock(MimeMessage.class));
        doThrow(new RuntimeException("SMTP 587 blocked")).when(mailSender).send(any(MimeMessage.class));
        when(wa.sendPaymentReceipt(any())).thenReturn(true);
        when(wa.sendSmsReceipt(any())).thenReturn(true);

        ReflectionTestUtils.setField(svc, "auditService", audit);
        ReflectionTestUtils.setField(svc, "whatsAppService", wa);
        ReflectionTestUtils.setField(svc, "mailSender", mailSender);
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        ReflectionTestUtils.setField(svc, "mailPassword", "apppass");

        PaymentSuccessEvent failEvt = new PaymentSuccessEvent(
                UUID.randomUUID(), "pat@example.com", "Pat", "Dr. Shah", 50000L, "INR",
                "pay_live_wa_sms", "order_live_wa_sms", Instant.now(), "+919104562000", "10:00 AM");

        // Without HTTPS fallback: throws for Kafka retry, AFTER running WhatsApp & SMS once
        assertThatThrownBy(() -> svc.onPaymentSuccess(failEvt)).isInstanceOf(RuntimeException.class);
        verify(wa, times(1)).sendPaymentReceipt(failEvt);
        verify(wa, times(1)).sendSmsReceipt(failEvt);
        verify(audit).recordLog(eq("order_live_wa_sms"), any(), eq(NotificationAuditLog.Channel.WHATSAPP),
                eq("+919104562000"), eq(NotificationAuditLog.Status.DELIVERED), any());
        verify(audit).recordLog(eq("order_live_wa_sms"), any(), eq(NotificationAuditLog.Channel.SMS),
                eq("+919104562000"), eq(NotificationAuditLog.Status.DELIVERED), any());

        // Kafka retry: WhatsApp & SMS must NOT duplicate; now wire HTTPS fallback and verify recovery
        HttpsEmailService httpsEmail = mock(HttpsEmailService.class);
        when(httpsEmail.isConfigured()).thenReturn(true);
        when(httpsEmail.preferHttps()).thenReturn(false);
        when(httpsEmail.getActiveProviderName()).thenReturn("Brevo HTTPS API");
        when(httpsEmail.sendEmail(any(), any(), any(), any(), any(), any(), any())).thenReturn("Brevo HTTPS API");
        ReflectionTestUtils.setField(svc, "httpsEmailService", httpsEmail);

        svc.onPaymentSuccess(failEvt);
        verify(httpsEmail, times(1)).sendEmail(any(), any(), eq("pat@example.com"), any(), any(), any(), any());
        verify(audit).recordLog(eq("order_live_wa_sms"), any(), eq(NotificationAuditLog.Channel.EMAIL),
                eq("pat@example.com"), eq(NotificationAuditLog.Status.DISPATCHED), any());
        verify(wa, times(1)).sendPaymentReceipt(failEvt);
        verify(wa, times(1)).sendSmsReceipt(failEvt);
    }

    @Test
    void authAndQueueEmailServicesFallbackToHttpsOnSmtpFailure() throws Exception {
        JavaMailSender mailSender = mock(JavaMailSender.class);
        when(mailSender.createMimeMessage()).thenReturn(mock(MimeMessage.class));
        doThrow(new RuntimeException("SMTP blocked")).when(mailSender).send(any(MimeMessage.class));

        HttpsEmailService httpsEmail = mock(HttpsEmailService.class);
        when(httpsEmail.isConfigured()).thenReturn(true);
        when(httpsEmail.preferHttps()).thenReturn(false);
        when(httpsEmail.sendEmail(any(), any(), any(), any(), any(), any(), any())).thenReturn("Brevo HTTPS API");

        User user = User.builder().id(UUID.randomUUID()).fullName("Hari Patel").email("patel@example.com").build();

        AuthEmailService authEmail = new AuthEmailService();
        ReflectionTestUtils.setField(authEmail, "mailSender", mailSender);
        ReflectionTestUtils.setField(authEmail, "httpsEmailService", httpsEmail);
        ReflectionTestUtils.setField(authEmail, "mailUsername", "bot@pulsecare.app");
        ReflectionTestUtils.setField(authEmail, "appBaseUrl", "http://localhost:5173");
        ReflectionTestUtils.setField(authEmail, "productName", "PulseCare");
        authEmail.sendPasswordResetEmail(user, "tok", 30);
        authEmail.sendPasswordResetOtpEmail(user, "123456", 10);

        QueueEmailService queueEmail = new QueueEmailService();
        ReflectionTestUtils.setField(queueEmail, "mailSender", mailSender);
        ReflectionTestUtils.setField(queueEmail, "httpsEmailService", httpsEmail);
        ReflectionTestUtils.setField(queueEmail, "mailUsername", "bot@pulsecare.app");
        ReflectionTestUtils.setField(queueEmail, "appBaseUrl", "http://localhost:5173");
        ReflectionTestUtils.setField(queueEmail, "productName", "PulseCare");
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");

        verify(httpsEmail, times(3)).sendEmail(any(), any(), eq("patel@example.com"), any(), any(), any(), any());
    }

    @Test
    @SuppressWarnings("unchecked")
    void coversRemainingHttpsEmailAndDispatcherBranches() throws Exception {
        // 1. HttpsEmailService: Resend-only, preferHttps=false/true, status < 200 and >= 300, null/empty attachments, firstNonBlank fallback
        HttpsEmailService resendOnly = new HttpsEmailService();
        HttpClient httpClient = mock(HttpClient.class);
        ReflectionTestUtils.setField(resendOnly, "httpClient", httpClient);
        ReflectionTestUtils.setField(resendOnly, "httpsFirst", true);
        assertThat(resendOnly.preferHttps()).isFalse(); // httpsFirst=true but not configured
        ReflectionTestUtils.setField(resendOnly, "httpsFirst", false);
        ReflectionTestUtils.setField(resendOnly, "resendApiKey", "re_only");
        assertThat(resendOnly.isConfigured()).isTrue();
        assertThat(resendOnly.preferHttps()).isFalse();
        assertThat(resendOnly.getActiveProviderName()).isEqualTo("Resend HTTPS API");

        ReflectionTestUtils.setField(resendOnly, "httpsFirst", true);
        assertThat(resendOnly.preferHttps()).isTrue();

        HttpResponse<String> okResp = mock(HttpResponse.class);
        when(okResp.statusCode()).thenReturn(200);
        when(okResp.body()).thenReturn("{\"id\":\"1\"}");

        HttpResponse<String> lowResp = mock(HttpResponse.class);
        when(lowResp.statusCode()).thenReturn(199);
        when(lowResp.body()).thenReturn("weird");

        HttpResponse<String> errResp = mock(HttpResponse.class);
        when(errResp.statusCode()).thenReturn(500);
        when(errResp.body()).thenReturn("server error");

        when(httpClient.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(okResp)   // Resend ok with null attachment + blank fromName
                .thenReturn(lowResp)  // Resend < 200 -> throws
                .thenReturn(errResp)  // Resend >= 300 -> throws
                .thenReturn(errResp)  // Brevo >= 300
                .thenReturn(okResp);  // Resend ok with empty byte[] + blank attachmentName

        // Resend succeeds with blank fromName and null attachment
        assertThat(resendOnly.sendEmail("", "   ", "to@e.com", "Sub", "<p>Hi</p>", null, null))
                .isEqualTo("Resend HTTPS API");
        // Resend returns 199 -> throws lastError
        assertThatThrownBy(() -> resendOnly.sendEmail("a@b.com", "Pulse", "to@e.com", "Sub", "<p>Hi</p>", new byte[0], "a.pdf"))
                .isInstanceOf(IllegalStateException.class);
        // Resend returns 500 -> throws lastError (covers >= 300 in sendViaResend)
        assertThatThrownBy(() -> resendOnly.sendEmail("a@b.com", "Pulse", "to@e.com", "Sub", "<p>Hi</p>", null, null))
                .isInstanceOf(IllegalStateException.class);

        // Brevo + Resend: Brevo returns 500, Resend succeeds with non-empty bytes but blank attachmentName
        ReflectionTestUtils.setField(resendOnly, "brevoApiKey", "br_key");
        ReflectionTestUtils.setField(resendOnly, "brevoFromEmail", "   ");
        assertThat(resendOnly.sendEmail(null, null, "to@e.com", "Sub", "<p>Hi</p>", new byte[]{1, 2}, "   "))
                .isEqualTo("Resend HTTPS API");

        // Brevo-only fails with < 200 (both null and empty byte[] attachments) -> skips Resend and throws lastError
        HttpsEmailService brevoOnly = new HttpsEmailService();
        ReflectionTestUtils.setField(brevoOnly, "httpClient", httpClient);
        ReflectionTestUtils.setField(brevoOnly, "brevoApiKey", "br_only");
        when(httpClient.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(lowResp);
        assertThatThrownBy(() -> brevoOnly.sendEmail("from@e.com", "Pulse", "to@e.com", "Sub", "<p>Hi</p>", null, null))
                .isInstanceOf(IllegalStateException.class);
        assertThatThrownBy(() -> brevoOnly.sendEmail("from@e.com", "Pulse", "to@e.com", "Sub", "<p>Hi</p>", new byte[0], "a.pdf"))
                .isInstanceOf(IllegalStateException.class);

        // Spy with isConfigured()=true and no keys -> lastError == null defensive branch
        HttpsEmailService spySvc = org.mockito.Mockito.spy(new HttpsEmailService());
        when(spySvc.isConfigured()).thenReturn(true);
        assertThatThrownBy(() -> spySvc.sendEmail("from@e.com", "Pulse", "to@e.com", "Sub", "<p>Hi</p>", null, null))
                .isInstanceOf(IllegalStateException.class);

        // Private firstNonBlank all-blank fallback
        String empty = ReflectionTestUtils.invokeMethod(HttpsEmailService.class, "firstNonBlank", new Object[]{new String[]{null, "  "}});
        assertThat(empty).isEmpty();

        // 2. AuthEmailService + QueueEmailService: HTTPS-first without SMTP, HTTPS-first throwing, SMTP+HTTPS fail fallback
        HttpsEmailService httpsOk = mock(HttpsEmailService.class);
        when(httpsOk.isConfigured()).thenReturn(true);
        when(httpsOk.preferHttps()).thenReturn(false);
        when(httpsOk.sendEmail(any(), any(), any(), any(), any(), any(), any())).thenReturn("Brevo HTTPS API");

        HttpsEmailService httpsFail = mock(HttpsEmailService.class);
        when(httpsFail.isConfigured()).thenReturn(true);
        when(httpsFail.preferHttps()).thenReturn(true);
        when(httpsFail.sendEmail(any(), any(), any(), any(), any(), any(), any())).thenThrow(new RuntimeException("HTTPS down"));

        HttpsEmailService httpsUnconfigured = mock(HttpsEmailService.class);
        when(httpsUnconfigured.isConfigured()).thenReturn(false);

        User user = User.builder().id(UUID.randomUUID()).fullName("Alex Doe").email("alex@example.com").build();

        AuthEmailService authEmail = new AuthEmailService();
        ReflectionTestUtils.setField(authEmail, "appBaseUrl", "http://localhost:5173");
        ReflectionTestUtils.setField(authEmail, "productName", "PulseCare");
        ReflectionTestUtils.setField(authEmail, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(authEmail, "mailUsername", null);
        // No SMTP, HTTPS configured & succeeds (mailUsername == null -> default sender)
        ReflectionTestUtils.setField(authEmail, "httpsEmailService", httpsOk);
        authEmail.sendPasswordResetOtpEmail(user, "654321", 10);
        // No SMTP, HTTPS configured & throws
        ReflectionTestUtils.setField(authEmail, "httpsEmailService", httpsFail);
        authEmail.sendPasswordResetOtpEmail(user, "654321", 10);
        // SMTP present AND HTTPS preferHttps=true
        JavaMailSender failingMailSender = mock(JavaMailSender.class);
        when(failingMailSender.createMimeMessage()).thenReturn(mock(MimeMessage.class));
        doThrow(new RuntimeException("SMTP fail")).when(failingMailSender).send(any(MimeMessage.class));
        ReflectionTestUtils.setField(authEmail, "mailSender", failingMailSender);
        ReflectionTestUtils.setField(authEmail, "mailUsername", "bot@pulsecare.app");
        authEmail.sendPasswordResetEmail(user, "tok2", 30);
        // SMTP fails AND HTTPS fallback fails
        when(httpsFail.preferHttps()).thenReturn(false);
        authEmail.sendPasswordResetEmail(user, "tok3", 30);

        QueueEmailService queueEmail = new QueueEmailService();
        ReflectionTestUtils.setField(queueEmail, "appBaseUrl", "http://localhost:5173");
        ReflectionTestUtils.setField(queueEmail, "productName", "PulseCare");
        ReflectionTestUtils.setField(queueEmail, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(queueEmail, "mailUsername", null);
        // Unconfigured httpsEmailService -> returns early
        ReflectionTestUtils.setField(queueEmail, "httpsEmailService", httpsUnconfigured);
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");
        // No SMTP, HTTPS configured & succeeds
        ReflectionTestUtils.setField(queueEmail, "httpsEmailService", httpsOk);
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");
        // No SMTP, HTTPS configured & throws
        ReflectionTestUtils.setField(queueEmail, "httpsEmailService", httpsFail);
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");
        // SMTP present AND preferHttps=true
        ReflectionTestUtils.setField(queueEmail, "mailSender", failingMailSender);
        ReflectionTestUtils.setField(queueEmail, "mailUsername", "bot@pulsecare.app");
        when(httpsFail.preferHttps()).thenReturn(true);
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");
        // SMTP fails AND HTTPS fallback fails
        when(httpsFail.preferHttps()).thenReturn(false);
        queueEmail.sendQueueAlertEmail(user, "Subj", "Head", "Body", "/appointments", "Open");
    }
}

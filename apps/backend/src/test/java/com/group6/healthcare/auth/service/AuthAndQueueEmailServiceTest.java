package com.group6.healthcare.auth.service;

import com.group6.healthcare.clinic.service.QueueEmailService;
import com.group6.healthcare.user.entity.User;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.test.util.ReflectionTestUtils;

import java.util.UUID;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class AuthAndQueueEmailServiceTest {

    @Test
    void authEmailServiceCoversLogFallbackSuccessAndFailure() {
        AuthEmailService svc = new AuthEmailService();
        ReflectionTestUtils.setField(svc, "appBaseUrl", "http://localhost:5173/");
        ReflectionTestUtils.setField(svc, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(svc, "productName", "PulseCare");
        User u = User.builder().id(UUID.randomUUID()).email("u@example.com").fullName("Aarav Patel").build();

        // 1. Blank SMTP credentials -> simulated log fallback
        ReflectionTestUtils.setField(svc, "mailUsername", "");
        svc.sendPasswordResetEmail(u, "tok123", 60);

        // 2. Configured JavaMailSender -> sends HTML email
        JavaMailSender sender = mock(JavaMailSender.class);
        MimeMessage mime = mock(MimeMessage.class);
        when(sender.createMimeMessage()).thenReturn(mime);
        ReflectionTestUtils.setField(svc, "mailSender", sender);
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        svc.sendPasswordResetEmail(u, "tok123", 60);
        verify(sender).send(mime);

        // 3. Exception swallowed safely
        doThrow(new RuntimeException("SMTP down")).when(sender).send(any(MimeMessage.class));
        svc.sendPasswordResetEmail(u, "tok123", 60);
    }

    @Test
    void queueEmailServiceCoversNullBlankSmtpSuccessAndFailure() {
        QueueEmailService svc = new QueueEmailService();
        ReflectionTestUtils.setField(svc, "appBaseUrl", "http://localhost:5173/");
        ReflectionTestUtils.setField(svc, "mailFrom", "custom@pulsecare.app");
        ReflectionTestUtils.setField(svc, "productName", "PulseCare");

        svc.sendQueueAlertEmail(null, "Subj", "Head", "Body", "/appointments", "Open");
        svc.sendQueueAlertEmail(User.builder().email("  ").build(), "Subj", "Head", "Body", "/appointments", "Open");

        User u = User.builder().id(UUID.randomUUID()).email("p@example.com").fullName("Meera").build();
        ReflectionTestUtils.setField(svc, "mailUsername", "");
        svc.sendQueueAlertEmail(u, "Subj", "Head", "Body", "appointments", "Open");

        JavaMailSender sender = mock(JavaMailSender.class);
        MimeMessage mime = mock(MimeMessage.class);
        when(sender.createMimeMessage()).thenReturn(mime);
        ReflectionTestUtils.setField(svc, "mailSender", sender);
        ReflectionTestUtils.setField(svc, "mailUsername", "bot@pulsecare.app");
        svc.sendQueueAlertEmail(u, "Subj", "Good news — earlier slot!", "Line 1\nLine <2> & \"more\"", "/other", "Respond");
        svc.sendQueueAlertEmail(u, "Subj", "Doctor Ready", "Join now", "/consultation/1", "Join");
        svc.sendQueueAlertEmail(u, "Subj", null, null, null, null);
        ReflectionTestUtils.setField(svc, "productName", "");
        svc.sendQueueAlertEmail(u, "Subj", "Head", "Body", "/other", "Open");
        verify(sender, org.mockito.Mockito.times(4)).send(mime);

        doThrow(new RuntimeException("SMTP error")).when(sender).send(any(MimeMessage.class));
        svc.sendQueueAlertEmail(u, "Subj", "Head", "Body", "/consultation/1", "Join");
    }
}


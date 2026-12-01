package com.group6.healthcare.clinic.service;

import com.group6.healthcare.user.entity.User;
import jakarta.mail.internet.MimeMessage;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.stereotype.Service;

/**
 * Privacy-safe transactional email helper for queue & early-invitation alerts.
 * Reuses the repository's JavaMailSender + tempCreds fallback pattern:
 * when {@code spring.mail.username} is blank, logs the email content to the
 * server terminal so local dev works without SMTP credentials.
 */
@Service
public class QueueEmailService {

    private static final Logger log = LoggerFactory.getLogger(QueueEmailService.class);

    @Autowired(required = false)
    private JavaMailSender mailSender;

    @Value("${spring.mail.username:}")
    private String mailUsername;

    @Value("${spring.mail.from:no-reply@pulsecare.app}")
    private String mailFrom;

    @Value("${app.base-url:http://localhost:5173}")
    private String appBaseUrl;

    @Value("${app.product-name:PulseCare}")
    private String productName;

    public void sendQueueAlertEmail(User recipient, String subject, String headline, String bodyText, String actionPath, String ctaLabel) {
        if (recipient == null || recipient.getEmail() == null || recipient.getEmail().isBlank()) {
            return;
        }
        String base = appBaseUrl.endsWith("/") ? appBaseUrl.substring(0, appBaseUrl.length() - 1) : appBaseUrl;
        String actionUrl = base + (actionPath != null && actionPath.startsWith("/") ? actionPath : "/appointments");

        log.info("[QUEUE EMAIL] To={} | Subject={} | Action={}", recipient.getEmail(), subject, actionUrl);

        if (mailSender == null || mailUsername == null || mailUsername.isBlank()) {
            log.warn("[QUEUE EMAIL] SMTP credentials not configured (tempCreds mode); email logged above without live SMTP delivery.");
            return;
        }

        try {
            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, false, "UTF-8");
            String sender = (mailFrom != null && !mailFrom.isBlank() && !mailFrom.equalsIgnoreCase("no-reply@pulsecare.app"))
                    ? mailFrom
                    : mailUsername;
            try {
                helper.setFrom(sender, productName);
            } catch (Exception ex) {
                helper.setFrom(sender);
            }
            helper.setTo(recipient.getEmail());
            helper.setSubject(subject);
            helper.setText(buildHtml(recipient.getFullName(), headline, bodyText, actionUrl, ctaLabel), true);
            mailSender.send(message);
            log.info("[QUEUE EMAIL] Sent to user id={}", recipient.getId());
        } catch (Exception e) {
            log.error("[QUEUE EMAIL] Failed to send email to user id={}", recipient.getId(), e);
        }
    }

    private String buildHtml(String fullName, String headline, String bodyText, String actionUrl, String ctaLabel) {
        String firstName = (fullName == null || fullName.isBlank()) ? "there" : fullName.split(" ")[0];
        return """
                <!doctype html>
                <html>
                <body style="font-family: Arial, sans-serif; background: #f3f7f6; padding: 24px; color: #0b3f3a;">
                  <div style="max-width: 520px; margin: 0 auto; background: #ffffff; border-radius: 12px; padding: 24px; border: 1px solid #d9ece7;">
                    <div style="font-size: 13px; font-weight: 700; color: #0f766e; text-transform: uppercase; letter-spacing: 0.06em;">%s</div>
                    <h2 style="margin: 10px 0 8px; color: #0b3f3a;">%s</h2>
                    <p style="margin: 0 0 12px; line-height: 1.5;">Hi %s,</p>
                    <p style="margin: 0 0 20px; line-height: 1.6; color: #334155;">%s</p>
                    <a href="%s" style="display: inline-block; background: #0f766e; color: #ffffff; text-decoration: none; padding: 11px 20px; border-radius: 8px; font-weight: 700;">%s</a>
                  </div>
                </body>
                </html>
                """.formatted(productName, headline, firstName, bodyText, actionUrl, ctaLabel);
    }
}

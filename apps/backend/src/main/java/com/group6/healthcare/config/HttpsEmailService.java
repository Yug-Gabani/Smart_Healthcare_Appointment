package com.group6.healthcare.config;

import org.json.JSONArray;
import org.json.JSONObject;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.Base64;

/**
 * HTTPS (port 443) transactional email transport for platforms like Render Free Tier
 * where outbound SMTP ports (25, 465, 587) are blocked.
 * Supports Brevo (preferred when BREVO_API_KEY is set) and Resend (RESEND_API_KEY).
 */
@Service
public class HttpsEmailService {

    private static final Logger log = LoggerFactory.getLogger(HttpsEmailService.class);
    private static final String BREVO_ENDPOINT = "https://api.brevo.com/v3/smtp/email";
    private static final String RESEND_ENDPOINT = "https://api.resend.com/emails";

    @Value("${app.mail.https-first:false}")
    private boolean httpsFirst = false;

    @Value("${app.mail.brevo.api-key:}")
    private String brevoApiKey = "";

    @Value("${app.mail.brevo.from-email:}")
    private String brevoFromEmail = "";

    @Value("${app.mail.resend.api-key:}")
    private String resendApiKey = "";

    @Value("${app.mail.resend.from-email:}")
    private String resendFromEmail = "";

    private HttpClient httpClient = HttpClient.newBuilder()
            .connectTimeout(Duration.ofSeconds(10))
            .build();

    public boolean isConfigured() {
        return hasText(brevoApiKey) || hasText(resendApiKey);
    }

    public boolean preferHttps() {
        return httpsFirst && isConfigured();
    }

    public String getActiveProviderName() {
        if (hasText(brevoApiKey)) {
            return "Brevo HTTPS API";
        }
        if (hasText(resendApiKey)) {
            return "Resend HTTPS API";
        }
        return "NONE";
    }

    /**
     * Sends an HTML email (with optional attachment) over HTTPS port 443.
     * Tries Brevo first if configured, then Resend if configured.
     */
    public String sendEmail(
            String defaultFromEmail,
            String fromName,
            String toEmail,
            String subject,
            String htmlBody,
            byte[] attachmentBytes,
            String attachmentName) throws Exception {

        if (!hasText(toEmail)) {
            throw new IllegalArgumentException("Recipient email is required");
        }
        if (!isConfigured()) {
            throw new IllegalStateException("No HTTPS email API key configured (set BREVO_API_KEY or RESEND_API_KEY)");
        }

        Exception lastError = null;
        if (hasText(brevoApiKey)) {
            try {
                sendViaBrevo(defaultFromEmail, fromName, toEmail, subject, htmlBody, attachmentBytes, attachmentName);
                return "Brevo HTTPS API";
            } catch (Exception ex) {
                lastError = ex;
                log.warn("[HTTPS EMAIL] Brevo failed for {}: {}", toEmail, ex.getMessage());
            }
        }

        if (hasText(resendApiKey)) {
            try {
                sendViaResend(defaultFromEmail, fromName, toEmail, subject, htmlBody, attachmentBytes, attachmentName);
                return "Resend HTTPS API";
            } catch (Exception ex) {
                lastError = ex;
                log.warn("[HTTPS EMAIL] Resend failed for {}: {}", toEmail, ex.getMessage());
            }
        }

        throw lastError != null ? lastError : new IllegalStateException("HTTPS email delivery failed");
    }

    private void sendViaBrevo(
            String defaultFromEmail,
            String fromName,
            String toEmail,
            String subject,
            String htmlBody,
            byte[] attachmentBytes,
            String attachmentName) throws Exception {

        String senderEmail = firstNonBlank(brevoFromEmail, defaultFromEmail, "no-reply@pulsecare.app");
        String senderName = hasText(fromName) ? fromName.trim() : "PulseCare Health Systems";

        JSONObject payload = new JSONObject();
        payload.put("sender", new JSONObject().put("email", senderEmail).put("name", senderName));
        payload.put("to", new JSONArray().put(new JSONObject().put("email", toEmail.trim())));
        payload.put("subject", subject);
        payload.put("htmlContent", htmlBody);

        if (attachmentBytes != null && attachmentBytes.length > 0 && hasText(attachmentName)) {
            payload.put("attachment", new JSONArray().put(new JSONObject()
                    .put("name", attachmentName)
                    .put("content", Base64.getEncoder().encodeToString(attachmentBytes))));
        }

        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create(BREVO_ENDPOINT))
                .header("api-key", brevoApiKey.trim())
                .header("Accept", "application/json")
                .header("Content-Type", "application/json")
                .timeout(Duration.ofSeconds(15))
                .POST(HttpRequest.BodyPublishers.ofString(payload.toString(), StandardCharsets.UTF_8))
                .build();

        HttpResponse<String> response = httpClient.send(request, HttpResponse.BodyHandlers.ofString());
        if (response.statusCode() < 200 || response.statusCode() >= 300) {
            throw new IllegalStateException("Brevo API returned HTTP " + response.statusCode() + ": " + response.body());
        }
        log.info("[HTTPS EMAIL] Sent email via Brevo to {} (HTTP {})", toEmail, response.statusCode());
    }

    private void sendViaResend(
            String defaultFromEmail,
            String fromName,
            String toEmail,
            String subject,
            String htmlBody,
            byte[] attachmentBytes,
            String attachmentName) throws Exception {

        String senderEmail = firstNonBlank(resendFromEmail, defaultFromEmail, "onboarding@resend.dev");
        String senderName = hasText(fromName) ? fromName.trim() : "PulseCare Health Systems";

        JSONObject payload = new JSONObject();
        payload.put("from", senderName + " <" + senderEmail + ">");
        payload.put("to", new JSONArray().put(toEmail.trim()));
        payload.put("subject", subject);
        payload.put("html", htmlBody);

        if (attachmentBytes != null && attachmentBytes.length > 0 && hasText(attachmentName)) {
            payload.put("attachments", new JSONArray().put(new JSONObject()
                    .put("filename", attachmentName)
                    .put("content", Base64.getEncoder().encodeToString(attachmentBytes))));
        }

        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create(RESEND_ENDPOINT))
                .header("Authorization", "Bearer " + resendApiKey.trim())
                .header("Accept", "application/json")
                .header("Content-Type", "application/json")
                .timeout(Duration.ofSeconds(15))
                .POST(HttpRequest.BodyPublishers.ofString(payload.toString(), StandardCharsets.UTF_8))
                .build();

        HttpResponse<String> response = httpClient.send(request, HttpResponse.BodyHandlers.ofString());
        if (response.statusCode() < 200 || response.statusCode() >= 300) {
            throw new IllegalStateException("Resend API returned HTTP " + response.statusCode() + ": " + response.body());
        }
        log.info("[HTTPS EMAIL] Sent email via Resend to {} (HTTP {})", toEmail, response.statusCode());
    }

    private static String firstNonBlank(String... candidates) {
        for (String candidate : candidates) {
            if (hasText(candidate)) {
                return candidate.trim();
            }
        }
        return "";
    }

    private static boolean hasText(String value) {
        return value != null && !value.isBlank();
    }
}

package com.group6.healthcare.payment.service;

import com.group6.healthcare.config.HttpsEmailService;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import jakarta.annotation.PostConstruct;
import jakarta.mail.internet.MimeMessage;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.stereotype.Service;

import java.text.NumberFormat;
import java.time.Instant;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArrayList;

@Service
public class PaymentReceiptEmailService {

    private static final Logger log = LoggerFactory.getLogger(PaymentReceiptEmailService.class);

    private final Set<String> processedPayments = ConcurrentHashMap.newKeySet();
    private final Set<String> messagingNotifiedPayments = ConcurrentHashMap.newKeySet();
    private final List<PaymentSuccessEvent> receivedEvents = new CopyOnWriteArrayList<>();

    @Autowired(required = false)
    private JavaMailSender mailSender;

    @Autowired(required = false)
    private HttpsEmailService httpsEmailService;

    @Autowired
    private WhatsAppNotificationService whatsAppService;

    @Autowired
    private PdfReceiptGeneratorService pdfGeneratorService;

    @Autowired(required = false)
    private NotificationAuditService auditService;

    @Autowired(required = false)
    private MinioStorageService minioStorageService;

    @Autowired(required = false)
    private org.springframework.data.redis.core.StringRedisTemplate redisTemplate;

    @Value("${spring.mail.username:}")
    private String mailUsername;

    @Value("${spring.mail.password:}")
    private String mailPassword;

    @Value("${spring.mail.from:no-reply@pulsecare.app}")
    private String mailFrom;

    @Value("${app.base-url:http://localhost:5173}")
    private String appBaseUrl = "http://localhost:5173";

    @Value("${app.public-api-url:${app.base-url:http://localhost:8080}}")
    private String publicApiUrl = "http://localhost:8080";

    private static final DateTimeFormatter EMAIL_IST_FORMATTER =
            DateTimeFormatter.ofPattern("dd MMM yyyy, hh:mm a 'IST'").withZone(ZoneId.of("Asia/Kolkata"));

    @PostConstruct
    public void init() {
        boolean mailConfigured = mailUsername != null && !mailUsername.isBlank()
                && mailPassword != null && !mailPassword.isBlank();
        if (!mailConfigured) {
            log.warn("[NOTIFICATIONS] SMTP Mail credentials not configured (MAIL_USERNAME / MAIL_PASSWORD are empty). "
                    + "Email receipts will be recorded as simulated in audit logs without actual delivery. "
                    + "To enable real email delivery, set MAIL_USERNAME and MAIL_PASSWORD in docker-compose.yml or environment.");
        } else {
            log.info("[NOTIFICATIONS] SMTP Mail sender active. Delivery address configured: {}", mailUsername);
        }
    }

    @KafkaListener(
            topics = KafkaPaymentConfig.PAYMENT_RECEIPT_TOPIC,
            groupId = "${spring.kafka.consumer.group-id:payment-receipt-group}",
            concurrency = "${spring.kafka.listener.concurrency:2}"
    )
    public void onPaymentSuccess(PaymentSuccessEvent event) {
        if (event == null || event.razorpayPaymentId() == null) {
            log.warn("[KAFKA CONSUMER] Received null or empty event/payment ID");
            return;
        }

        // 1. Enterprise Distributed Idempotency (Redis cluster + local fallback)
        boolean isDuplicate = false;
        if (redisTemplate != null) {
            try {
                Boolean wasSet = redisTemplate.opsForValue().setIfAbsent(
                        "payment:notified:" + event.razorpayPaymentId(), "1", java.time.Duration.ofDays(7));
                isDuplicate = Boolean.FALSE.equals(wasSet);
            } catch (Exception ex) {
                isDuplicate = !processedPayments.add(event.razorpayPaymentId());
            }
        } else {
            isDuplicate = !processedPayments.add(event.razorpayPaymentId());
        }

        if (isDuplicate) {
            log.info("[KAFKA CONSUMER] Distributed duplicate event for payment {} — SKIPPING", event.razorpayPaymentId());
            return;
        }

        receivedEvents.add(0, event);
        log.info("[KAFKA CONSUMER] Ingested PaymentSuccessEvent for order {} (Payment: {})",
                event.razorpayOrderId(), event.razorpayPaymentId());

        // 2. Generate PDF Receipt & Offload to MinIO/S3 Storage
        byte[] pdfBytes = null;
        String s3DownloadUrl = null;
        try {
            pdfBytes = pdfGeneratorService.generateReceiptPdf(event);
            if (minioStorageService != null && pdfBytes != null) {
                s3DownloadUrl = minioStorageService.uploadReceiptPdf(event.razorpayOrderId(), pdfBytes);
            }
        } catch (Exception ex) {
            log.warn("[KAFKA CONSUMER] Could not generate/store PDF receipt attachment: {}", ex.getMessage());
        }

        // 3. Dispatch Email with PDF Attachment (SMTP with HTTPS API fallback for Render)
        RuntimeException emailRetryException = null;
        try {
            String transportUsed = sendEmailReceipt(event, pdfBytes);
            if (auditService != null) {
                String auditMsg = transportUsed != null
                        ? "Official medical PDF receipt dispatched via " + transportUsed + " to " + event.userEmail()
                        : "Simulated dispatch (email credentials pending): PDF receipt generated for " + event.userEmail();

                auditService.recordLog(
                        event.razorpayOrderId(),
                        event.appointmentId(),
                        NotificationAuditLog.Channel.EMAIL,
                        event.userEmail(),
                        NotificationAuditLog.Status.DISPATCHED,
                        auditMsg
                );
            }
        } catch (Exception ex) {
            log.error("[KAFKA CONSUMER] Email dispatch failed: {}", ex.getMessage(), ex);
            if (auditService != null) {
                auditService.recordLog(
                        event.razorpayOrderId(),
                        event.appointmentId(),
                        NotificationAuditLog.Channel.EMAIL,
                        event.userEmail(),
                        NotificationAuditLog.Status.FAILED,
                        "Email dispatch error: " + ex.getMessage()
                );
            }
            if (!isTestOrderId(event.razorpayOrderId())) {
                emailRetryException = new RuntimeException("Email dispatch failed, triggering Kafka retry/DLQ", ex);
            }
        }

        // 4. Dispatch WhatsApp & SMS Notifications even if Email failed (guarded against duplicate retries)
        if (whatsAppService != null && messagingNotifiedPayments.add(event.razorpayPaymentId())) {
            dispatchWhatsAppAndSms(event);
        }

        if (emailRetryException != null) {
            processedPayments.remove(event.razorpayPaymentId());
            throw emailRetryException;
        }
    }

    private void dispatchWhatsAppAndSms(PaymentSuccessEvent event) {
        try {
            boolean sent = whatsAppService.sendPaymentReceipt(event);
            if (auditService != null) {
                if (sent) {
                    auditService.recordLog(
                            event.razorpayOrderId(),
                            event.appointmentId(),
                            NotificationAuditLog.Channel.WHATSAPP,
                            event.phoneNumber(),
                            NotificationAuditLog.Status.DELIVERED,
                            "WhatsApp confirmation and receipt link delivered to " + event.phoneNumber()
                    );
                } else {
                    auditService.recordLog(
                            event.razorpayOrderId(),
                            event.appointmentId(),
                            NotificationAuditLog.Channel.WHATSAPP,
                            event.phoneNumber(),
                            NotificationAuditLog.Status.PENDING,
                            "WhatsApp dispatch skipped: credentials or sandbox opt-in not ready (check META_WHATSAPP_TOKEN or TWILIO_*)"
                    );
                }
            }
        } catch (Exception ex) {
            log.error("[KAFKA CONSUMER] WhatsApp notification failed: {}", ex.getMessage());
            if (auditService != null) {
                auditService.recordLog(
                        event.razorpayOrderId(),
                        event.appointmentId(),
                        NotificationAuditLog.Channel.WHATSAPP,
                        event.phoneNumber(),
                        NotificationAuditLog.Status.FAILED,
                        "WhatsApp dispatch error: " + ex.getMessage()
                );
            }
        }

        try {
            boolean smsSent = whatsAppService.sendSmsReceipt(event);
            if (auditService != null) {
                if (smsSent) {
                    auditService.recordLog(
                            event.razorpayOrderId(),
                            event.appointmentId(),
                            NotificationAuditLog.Channel.SMS,
                            event.phoneNumber(),
                            NotificationAuditLog.Status.DELIVERED,
                            "SMS booking confirmation and receipt link delivered to " + event.phoneNumber()
                    );
                } else {
                    auditService.recordLog(
                            event.razorpayOrderId(),
                            event.appointmentId(),
                            NotificationAuditLog.Channel.SMS,
                            event.phoneNumber(),
                            NotificationAuditLog.Status.PENDING,
                            "SMS dispatch skipped: configure TWILIO_SMS_FROM_NUMBER (or TWILIO_MESSAGING_SERVICE_SID)"
                    );
                }
            }
        } catch (Exception ex) {
            log.error("[KAFKA CONSUMER] SMS notification failed: {}", ex.getMessage());
            if (auditService != null) {
                auditService.recordLog(
                        event.razorpayOrderId(),
                        event.appointmentId(),
                        NotificationAuditLog.Channel.SMS,
                        event.phoneNumber(),
                        NotificationAuditLog.Status.FAILED,
                        "SMS dispatch error: " + ex.getMessage()
                );
            }
        }
    }

    private static boolean isTestOrderId(String orderId) {
        return orderId != null && (orderId.startsWith("order_sim_")
                || orderId.startsWith("order_sb_")
                || orderId.startsWith("order_free_")
                || orderId.startsWith("order_test_"));
    }

    /**
     * Dead Letter Queue (DLQ) Consumer for poison pills and unrecoverable delivery errors.
     */
    @KafkaListener(
            topics = KafkaPaymentConfig.PAYMENT_RECEIPT_DLQ_TOPIC,
            groupId = "payment-receipt-dlq-group"
    )
    public void onDeadLetterEvent(PaymentSuccessEvent event) {
        if (event == null) return;
        log.error("[KAFKA DLQ CONSUMER] Poison pill received in DLQ topic '{}' for order {} (Payment ID: {})",
                KafkaPaymentConfig.PAYMENT_RECEIPT_DLQ_TOPIC, event.razorpayOrderId(), event.razorpayPaymentId());

        if (auditService != null) {
            auditService.recordLog(
                    event.razorpayOrderId(),
                    event.appointmentId(),
                    NotificationAuditLog.Channel.DLQ,
                    event.userEmail(),
                    NotificationAuditLog.Status.DLQ_ROUTED,
                    "Max consumer retry attempts exhausted. Message safely quarantined in Dead Letter Queue (DLQ)."
            );
        }
    }

    private String sendEmailReceipt(PaymentSuccessEvent event, byte[] pdfBytes) throws Exception {
        if (event.userEmail() == null || event.userEmail().isBlank()) {
            log.warn("[EMAIL SERVICE] No recipient email specified in PaymentSuccessEvent.");
            return null;
        }

        String effectiveFrom = (mailUsername != null && !mailUsername.isBlank())
                ? mailUsername
                : ((mailFrom != null && !mailFrom.isBlank()) ? mailFrom : "noreply@pulsecare.com");

        boolean hasSmtpCredentials = mailSender != null
                && mailUsername != null && !mailUsername.isBlank()
                && mailPassword != null && !mailPassword.isBlank();
        boolean hasHttps = httpsEmailService != null && httpsEmailService.isConfigured();

        if (!hasSmtpCredentials && !hasHttps) {
            log.info("[EMAIL SERVICE] (Simulated Delivery) Gmail SMTP password not configured in .env. PDF receipt invoice ({} bytes) generated successfully for recipient: {}",
                    pdfBytes != null ? pdfBytes.length : 0, event.userEmail());
            return null;
        }

        String subject = "PulseCare — Booking Confirmed & Tax Invoice [" + event.razorpayOrderId() + "]";
        String htmlBody = buildHtmlEmail(event);
        String attachmentName = (pdfBytes != null && pdfBytes.length > 0)
                ? "PulseCare_Invoice_" + event.razorpayOrderId() + ".pdf"
                : null;

        if (hasHttps && (!hasSmtpCredentials || httpsEmailService.preferHttps())) {
            String provider = httpsEmailService.sendEmail(
                    effectiveFrom, "PulseCare Health Systems", event.userEmail(), subject, htmlBody, pdfBytes, attachmentName);
            log.info("[EMAIL SERVICE] Sent live confirmation email with PDF invoice via {} to {}", provider, event.userEmail());
            return provider;
        }

        try {
            MimeMessage mimeMessage = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(mimeMessage, true, "UTF-8");

            helper.setFrom(effectiveFrom, "PulseCare Health Systems");
            helper.setTo(event.userEmail());
            helper.setSubject(subject);
            helper.setText(htmlBody, true);

            if (attachmentName != null) {
                helper.addAttachment(attachmentName, new ByteArrayResource(pdfBytes), "application/pdf");
            }

            mailSender.send(mimeMessage);
            log.info("[EMAIL SERVICE] Sent live confirmation email with PDF invoice to {}", event.userEmail());
            return "SMTP";
        } catch (Exception smtpEx) {
            if (hasHttps) {
                log.warn("[EMAIL SERVICE] SMTP delivery failed ({}). Falling back to {}...",
                        smtpEx.getMessage(), httpsEmailService.getActiveProviderName());
                String provider = httpsEmailService.sendEmail(
                        effectiveFrom, "PulseCare Health Systems", event.userEmail(), subject, htmlBody, pdfBytes, attachmentName);
                log.info("[EMAIL SERVICE] Sent live confirmation email via fallback {} to {}", provider, event.userEmail());
                return provider;
            }
            throw smtpEx;
        }
    }

    private String buildHtmlEmail(PaymentSuccessEvent event) {
        String formattedAmount = NumberFormat.getCurrencyInstance(new Locale("en", "IN"))
                .format(event.amountPaise() / 100.0);
        String slotTime = textOrDefault(event.slotTime(), "Today 02:00 PM");
        String patientName = textOrDefault(event.patientName(), "Patient");
        String doctorName = textOrDefault(event.doctorName(), "Specialist Consultant");
        String orderId = textOrDefault(event.razorpayOrderId(), "N/A");
        String paymentId = textOrDefault(event.razorpayPaymentId(), "N/A");
        String invoiceRef = "INV-" + orderId.replace("order_", "");
        String confirmedAt = event.timestamp() != null
                ? EMAIL_IST_FORMATTER.format(event.timestamp())
                : EMAIL_IST_FORMATTER.format(Instant.now());
        String webBase = textOrDefault(appBaseUrl, "http://localhost:5173").replaceAll("/+$", "");
        String apiBase = textOrDefault(publicApiUrl, "http://localhost:8080").replaceAll("/+$", "");
        String appointmentsUrl = webBase + "/appointments";
        String pdfDownloadUrl = apiBase + "/api/v1/payments/receipt/" + orderId + "/pdf";

        return """
            <!DOCTYPE html>
            <html lang="en">
            <head>
              <meta charset="utf-8"/>
              <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
              <title>PulseCare Booking Confirmation</title>
            </head>
            <body style="margin:0;padding:0;background-color:#eff5f4;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#0f172a;">
              <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#eff5f4;padding:28px 14px;">
                <tr>
                  <td align="center">
                    <table role="presentation" width="620" cellspacing="0" cellpadding="0" border="0" style="max-width:620px;width:100%%;background-color:#ffffff;border-radius:16px;overflow:hidden;border:1px solid #d5e5e1;">
                      <!-- Header Banner -->
                      <tr>
                        <td style="background-color:#0b3f3a;padding:26px 28px;border-bottom:4px solid #14b8a6;">
                          <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0">
                            <tr>
                              <td valign="middle">
                                <table role="presentation" cellspacing="0" cellpadding="0" border="0">
                                  <tr>
                                    <td width="34" height="34" align="center" valign="middle" style="background-color:#14b8a6;border-radius:8px;color:#0b3f3a;font-size:20px;font-weight:800;line-height:34px;">+</td>
                                    <td style="padding-left:12px;">
                                      <div style="font-size:11px;font-weight:700;letter-spacing:1.6px;color:#5eead4;text-transform:uppercase;">PulseCare Health Systems</div>
                                      <div style="font-size:21px;font-weight:800;color:#ffffff;margin-top:2px;letter-spacing:-0.3px;">Appointment Confirmed</div>
                                    </td>
                                  </tr>
                                </table>
                              </td>
                              <td align="right" valign="middle">
                                <span style="display:inline-block;background-color:#064e3b;border:1px solid #34d399;color:#a7f3d0;font-size:11px;font-weight:700;padding:6px 12px;border-radius:999px;letter-spacing:0.6px;text-transform:uppercase;">Paid &amp; Verified</span>
                              </td>
                            </tr>
                          </table>
                        </td>
                      </tr>

                      <!-- Intro + Highlight Appointment Pass -->
                      <tr>
                        <td style="padding:28px 28px 18px 28px;">
                          <p style="margin:0 0 10px 0;font-size:15px;line-height:1.5;color:#0f172a;">Dear <strong>%s</strong>,</p>
                          <p style="margin:0 0 20px 0;font-size:14px;line-height:1.6;color:#475569;">
                            Your consultation is officially locked in. We have verified your payment and attached your official tax invoice below for your medical or insurance records.
                          </p>

                          <!-- Hero Consultation Pass -->
                          <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#f0fdfa;border:1px solid #99f6e4;border-left:4px solid #0f766e;border-radius:12px;">
                            <tr>
                              <td style="padding:18px 20px;">
                                <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0">
                                  <tr>
                                    <td width="62%%" valign="top" style="padding-right:12px;">
                                      <div style="font-size:11px;font-weight:700;letter-spacing:0.9px;color:#0f766e;text-transform:uppercase;">Consulting Specialist</div>
                                      <div style="font-size:17px;font-weight:800;color:#0b3f3a;margin-top:4px;">%s</div>
                                      <div style="margin-top:10px;">
                                        <span style="display:inline-block;background-color:#ffffff;border:1px solid #99f6e4;color:#0f766e;font-size:12px;font-weight:700;padding:5px 10px;border-radius:6px;">Scheduled: %s</span>
                                      </div>
                                    </td>
                                    <td width="38%%" valign="top" align="right">
                                      <div style="font-size:11px;font-weight:700;letter-spacing:0.9px;color:#64748b;text-transform:uppercase;">Total Paid</div>
                                      <div style="font-size:24px;font-weight:800;color:#0b3f3a;margin-top:4px;">%s</div>
                                      <div style="font-size:11px;color:#0f766e;font-weight:600;margin-top:4px;">%s</div>
                                    </td>
                                  </tr>
                                </table>
                              </td>
                            </tr>
                          </table>
                        </td>
                      </tr>

                      <!-- Structured Receipt Ledger -->
                      <tr>
                        <td style="padding:0 28px 20px 28px;">
                          <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;">
                            <tr>
                              <td colspan="2" style="padding:12px 18px;border-bottom:1px solid #e2e8f0;font-size:11px;font-weight:700;letter-spacing:0.9px;color:#475569;text-transform:uppercase;">Payment &amp; Booking Reference</td>
                            </tr>
                            <tr>
                              <td style="padding:10px 18px;font-size:13px;color:#64748b;border-bottom:1px solid #eef2f7;">Patient Name</td>
                              <td align="right" style="padding:10px 18px;font-size:13px;font-weight:600;color:#0f172a;border-bottom:1px solid #eef2f7;">%s</td>
                            </tr>
                            <tr>
                              <td style="padding:10px 18px;font-size:13px;color:#64748b;border-bottom:1px solid #eef2f7;">Confirmed At</td>
                              <td align="right" style="padding:10px 18px;font-size:13px;font-weight:600;color:#0f172a;border-bottom:1px solid #eef2f7;">%s</td>
                            </tr>
                            <tr>
                              <td style="padding:10px 18px;font-size:13px;color:#64748b;border-bottom:1px solid #eef2f7;">Razorpay Order ID</td>
                              <td align="right" style="padding:10px 18px;font-size:12px;font-family:Consolas,'Courier New',monospace;color:#0f172a;border-bottom:1px solid #eef2f7;">%s</td>
                            </tr>
                            <tr>
                              <td style="padding:10px 18px;font-size:13px;color:#64748b;border-bottom:1px solid #eef2f7;">Transaction Payment ID</td>
                              <td align="right" style="padding:10px 18px;font-size:12px;font-family:Consolas,'Courier New',monospace;color:#0f172a;border-bottom:1px solid #eef2f7;">%s</td>
                            </tr>
                            <tr>
                              <td style="padding:10px 18px;font-size:13px;color:#64748b;">Tax Category</td>
                              <td align="right" style="padding:10px 18px;font-size:12px;font-weight:600;color:#166534;">SAC 999312 (GST Exempt Healthcare)</td>
                            </tr>
                          </table>
                        </td>
                      </tr>

                      <!-- Action Buttons -->
                      <tr>
                        <td style="padding:0 28px 22px 28px;">
                          <table role="presentation" cellspacing="0" cellpadding="0" border="0">
                            <tr>
                              <td style="border-radius:8px;background-color:#0f766e;">
                                <a href="%s" style="display:inline-block;padding:12px 20px;font-size:13px;font-weight:700;color:#ffffff;text-decoration:none;border-radius:8px;">Open My Consultations</a>
                              </td>
                              <td width="12"></td>
                              <td style="border-radius:8px;background-color:#ffffff;border:1px solid #0f766e;">
                                <a href="%s" style="display:inline-block;padding:11px 18px;font-size:13px;font-weight:700;color:#0f766e;text-decoration:none;border-radius:8px;">Download PDF Invoice</a>
                              </td>
                            </tr>
                          </table>
                        </td>
                      </tr>

                      <!-- Attachment & Visit Prep Notice -->
                      <tr>
                        <td style="padding:0 28px 24px 28px;">
                          <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#ecfdf5;border:1px solid #bbf7d0;border-radius:10px;">
                            <tr>
                              <td style="padding:14px 18px;">
                                <div style="font-size:13px;font-weight:700;color:#166534;margin-bottom:6px;">Before Your Consultation &amp; Attached Invoice</div>
                                <div style="font-size:12px;line-height:1.65;color:#14532d;">
                                  1. Your official PDF Medical Tax Receipt is attached directly to this email (OPD/Telehealth claim eligible).<br/>
                                  2. Queue check-in opens 15 minutes before your scheduled slot under <strong>My Consultations</strong>.<br/>
                                  3. Keep recent prescriptions, lab reports, or symptom notes ready to share with your specialist.
                                </div>
                              </td>
                            </tr>
                          </table>
                        </td>
                      </tr>

                      <!-- Footer -->
                      <tr>
                        <td style="background-color:#f8fafc;padding:16px 28px;border-top:1px solid #e2e8f0;text-align:center;">
                          <div style="font-size:12px;font-weight:600;color:#475569;">PulseCare Health Systems</div>
                          <div style="font-size:11px;color:#94a3b8;margin-top:4px;">24x7 Digital Clinical Infrastructure &bull; Secure HMAC-Verified Payment Receipt</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </body>
            </html>
            """.formatted(
                escapeHtml(patientName),
                escapeHtml(doctorName),
                escapeHtml(slotTime),
                escapeHtml(formattedAmount),
                escapeHtml(invoiceRef),
                escapeHtml(patientName),
                escapeHtml(confirmedAt),
                escapeHtml(orderId),
                escapeHtml(paymentId),
                appointmentsUrl,
                pdfDownloadUrl
        );
    }

    private static String textOrDefault(String value, String fallback) {
        return (value != null && !value.isBlank()) ? value.trim() : fallback;
    }

    private static String escapeHtml(String raw) {
        return raw.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;");
    }

    public List<PaymentSuccessEvent> getReceivedEvents() {
        return Collections.unmodifiableList(receivedEvents);
    }

    public Set<String> getProcessedPayments() {
        return Collections.unmodifiableSet(processedPayments);
    }
}


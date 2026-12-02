package com.group6.healthcare.clinic.service;

import com.group6.healthcare.config.HttpsEmailService;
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

    @Autowired(required = false)
    private HttpsEmailService httpsEmailService;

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

        boolean hasSmtp = mailSender != null && mailUsername != null && !mailUsername.isBlank();
        boolean hasHttps = httpsEmailService != null && httpsEmailService.isConfigured();

        if (!hasSmtp && !hasHttps) {
            log.warn("[QUEUE EMAIL] SMTP credentials not configured (tempCreds mode); email logged above without live SMTP delivery.");
            return;
        }

        String sender = (mailFrom != null && !mailFrom.isBlank() && !mailFrom.equalsIgnoreCase("no-reply@pulsecare.app"))
                ? mailFrom
                : (mailUsername != null ? mailUsername : "no-reply@pulsecare.app");
        String html = buildHtml(recipient.getFullName(), headline, bodyText, actionUrl, ctaLabel);

        if (hasHttps && (!hasSmtp || httpsEmailService.preferHttps())) {
            try {
                httpsEmailService.sendEmail(sender, productName, recipient.getEmail(), subject, html, null, null);
                log.info("[QUEUE EMAIL] Sent via HTTPS to user id={}", recipient.getId());
                return;
            } catch (Exception e) {
                log.error("[QUEUE EMAIL] Failed to send email via HTTPS to user id={}", recipient.getId(), e);
                return;
            }
        }

        try {
            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, false, "UTF-8");
            try {
                helper.setFrom(sender, productName);
            } catch (Exception ex) {
                helper.setFrom(sender);
            }
            helper.setTo(recipient.getEmail());
            helper.setSubject(subject);
            helper.setText(html, true);
            mailSender.send(message);
            log.info("[QUEUE EMAIL] Sent to user id={}", recipient.getId());
        } catch (Exception e) {
            if (hasHttps) {
                try {
                    httpsEmailService.sendEmail(sender, productName, recipient.getEmail(), subject, html, null, null);
                    log.info("[QUEUE EMAIL] Sent via HTTPS fallback to user id={}", recipient.getId());
                    return;
                } catch (Exception httpsEx) {
                    log.error("[QUEUE EMAIL] Failed to send email via HTTPS fallback to user id={}", recipient.getId(), httpsEx);
                    return;
                }
            }
            log.error("[QUEUE EMAIL] Failed to send email to user id={}", recipient.getId(), e);
        }
    }

    private String buildHtml(String fullName, String headline, String bodyText, String actionUrl, String ctaLabel) {
        String brandName = (productName != null && !productName.isBlank()) ? productName : "PulseCare";
        String firstName = (fullName == null || fullName.isBlank()) ? "there" : fullName.trim().split("\\s+")[0];
        boolean isEarlyOffer = (headline != null && headline.toLowerCase(java.util.Locale.ROOT).contains("earlier"))
                || actionUrl.contains("/appointments");

        String badgeBg = isEarlyOffer ? "#fef3c7" : "#dcfce7";
        String badgeBorder = isEarlyOffer ? "#f59e0b" : "#34d399";
        String badgeTextColor = isEarlyOffer ? "#92400e" : "#166534";
        String badgeText = isEarlyOffer ? "PRIORITY EARLY SLOT OFFER" : "CONSULTATION READY NOW";
        String guideTitle = isEarlyOffer ? "Your Options" : "Quick Check-In Steps";
        String guideSteps = isEarlyOffer
                ? "1. Click below and choose <strong>Accept Offer</strong> to enter the waiting queue early.<br/>"
                        + "2. Or select <strong>Decline</strong> to seamlessly keep your original appointment window."
                : "1. Open your consultation room immediately using the button below.<br/>"
                        + "2. Keep your camera, microphone, and recent notes ready for the doctor.";

        String safeHeadline = escapeHtml(headline);
        String safeBody = escapeHtml(bodyText).replace("\n", "<br/>");
        String safeCta = escapeHtml(ctaLabel);
        String safeActionUrl = escapeHtml(actionUrl);

        return """
                <!doctype html>
                <html lang="en">
                <head>
                  <meta charset="utf-8"/>
                  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
                </head>
                <body style="margin:0;padding:0;background-color:#eff5f4;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#0f172a;">
                  <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#eff5f4;padding:28px 14px;">
                    <tr>
                      <td align="center">
                        <table role="presentation" width="580" cellspacing="0" cellpadding="0" border="0" style="max-width:580px;width:100%%;background-color:#ffffff;border-radius:16px;overflow:hidden;border:1px solid #d5e5e1;">
                          <!-- Top Deep Teal Header -->
                          <tr>
                            <td style="background-color:#0b3f3a;padding:22px 26px;border-bottom:4px solid #14b8a6;">
                              <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0">
                                <tr>
                                  <td valign="middle">
                                    <table role="presentation" cellspacing="0" cellpadding="0" border="0">
                                      <tr>
                                        <td width="30" height="30" align="center" valign="middle" style="background-color:#14b8a6;border-radius:7px;color:#0b3f3a;font-size:18px;font-weight:800;line-height:30px;">+</td>
                                        <td style="padding-left:10px;font-size:13px;font-weight:800;letter-spacing:1.4px;color:#ffffff;text-transform:uppercase;">%s CLINICAL QUEUE</td>
                                      </tr>
                                    </table>
                                  </td>
                                  <td align="right" valign="middle">
                                    <span style="display:inline-block;background-color:%s;border:1px solid %s;color:%s;font-size:10px;font-weight:800;padding:5px 10px;border-radius:999px;letter-spacing:0.6px;text-transform:uppercase;">%s</span>
                                  </td>
                                </tr>
                              </table>
                            </td>
                          </tr>

                          <!-- Body Content -->
                          <tr>
                            <td style="padding:28px 26px 20px 26px;">
                              <h2 style="margin:0 0 12px 0;font-size:21px;line-height:1.3;font-weight:800;color:#0b3f3a;letter-spacing:-0.2px;">%s</h2>
                              <p style="margin:0 0 16px 0;font-size:15px;color:#0f172a;">Hi <strong>%s</strong>,</p>

                              <!-- Highlighted Clinical Alert Card -->
                              <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#f0fdfa;border:1px solid #99f6e4;border-left:4px solid #0f766e;border-radius:10px;margin-bottom:20px;">
                                <tr>
                                  <td style="padding:16px 18px;font-size:14px;line-height:1.65;color:#1e293b;">%s</td>
                                </tr>
                              </table>

                              <!-- CTA Button -->
                              <table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin-bottom:20px;">
                                <tr>
                                  <td style="border-radius:9px;background-color:#0f766e;">
                                    <a href="%s" style="display:inline-block;padding:13px 24px;font-size:14px;font-weight:700;color:#ffffff;text-decoration:none;border-radius:9px;">%s &rarr;</a>
                                  </td>
                                </tr>
                              </table>

                              <!-- Two-Step Guidance Box -->
                              <table role="presentation" width="100%%" cellspacing="0" cellpadding="0" border="0" style="background-color:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;">
                                <tr>
                                  <td style="padding:14px 18px;">
                                    <div style="font-size:11px;font-weight:800;letter-spacing:0.8px;color:#0f766e;text-transform:uppercase;margin-bottom:6px;">%s</div>
                                    <div style="font-size:13px;line-height:1.65;color:#475569;">%s</div>
                                  </td>
                                </tr>
                              </table>

                              <p style="margin:16px 0 0 0;font-size:11px;color:#94a3b8;word-break:break-all;">
                                Button not working? Open directly: <a href="%s" style="color:#0f766e;text-decoration:underline;">%s</a>
                              </p>
                            </td>
                          </tr>

                          <!-- Footer -->
                          <tr>
                            <td style="background-color:#f8fafc;padding:15px 26px;border-top:1px solid #e2e8f0;text-align:center;">
                              <div style="font-size:12px;font-weight:600;color:#475569;">%s Health Systems</div>
                              <div style="font-size:11px;color:#94a3b8;margin-top:3px;">Live Patient Queue &bull; Real-Time Consultation Dispatch</div>
                            </td>
                          </tr>
                        </table>
                      </td>
                    </tr>
                  </table>
                </body>
                </html>
                """.formatted(
                escapeHtml(brandName),
                badgeBg, badgeBorder, badgeTextColor, badgeText,
                safeHeadline,
                escapeHtml(firstName),
                safeBody,
                safeActionUrl, safeCta,
                guideTitle, guideSteps,
                safeActionUrl, safeActionUrl,
                escapeHtml(brandName));
    }

    private static String escapeHtml(String raw) {
        if (raw == null) return "";
        return raw.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;");
    }
}

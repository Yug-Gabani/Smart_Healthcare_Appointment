package com.group6.healthcare.payment;

import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Instant;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class WhatsAppNotificationServiceTest {

    private WhatsAppNotificationService whatsAppService;

    @BeforeEach
    void setUp() {
        whatsAppService = new WhatsAppNotificationService();
    }

    @Test
    void shouldNormalizeVariousPhoneFormats() {
        assertThat(whatsAppService.normalizePhoneNumber("9876543210")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("+919876543210")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("+17372508034")).isEqualTo("+17372508034");
        assertThat(whatsAppService.normalizePhoneNumber("+91 (987) 654-3210")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber(null)).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("   ")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("---")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("+")).isEqualTo("+919876543210");
        assertThat(whatsAppService.normalizePhoneNumber("09330343891")).isEqualTo("+919330343891");
        assertThat(whatsAppService.normalizePhoneNumber("18005551234")).isEqualTo("+18005551234");
        assertThat(whatsAppService.normalizePhoneNumber("091234567890")).isEqualTo("+091234567890");
        assertThat(whatsAppService.normalizePhoneNumber("whatsapp:9330343891")).isEqualTo("+919330343891");
        assertThat(whatsAppService.normalizePhoneNumber("whatsapp:+919330343891")).isEqualTo("+919330343891");
    }

    @Test
    void shouldReturnFalseWhenDisabled() {
        ReflectionTestUtils.setField(whatsAppService, "whatsappEnabled", false);
        assertThat(whatsAppService.sendPaymentReceipt(null)).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "whatsappEnabled", true);
        assertThat(whatsAppService.sendPaymentReceipt(null)).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "whatsappEnabled", false);

        PaymentSuccessEvent event = new PaymentSuccessEvent(
                UUID.randomUUID(),
                "test@pulsecare.com",
                "John Doe",
                "Dr. Smith",
                50000L,
                "INR",
                "pay_test",
                "order_test",
                Instant.now(),
                "+919876543210",
                "Today 02:00 PM"
        );

        boolean result = whatsAppService.sendPaymentReceipt(event);
        assertThat(result).isFalse();
    }

    @Test
    @SuppressWarnings("unchecked")
    void shouldSupportTwilioBodyFallbackContentSidAndSmsChannels() throws Exception {
        assertThat(NotificationAuditLog.Channel.valueOf("SMS")).isEqualTo(NotificationAuditLog.Channel.SMS);

        HttpClient httpMock = mock(HttpClient.class);
        HttpResponse<String> okResp = mock(HttpResponse.class);
        when(okResp.statusCode()).thenReturn(201);
        when(okResp.body()).thenReturn("{\"sid\":\"SM123\"}");
        HttpResponse<String> errResp = mock(HttpResponse.class);
        when(errResp.statusCode()).thenReturn(400);
        when(errResp.body()).thenReturn("{\"code\":21654}");
        HttpResponse<String> srvErrResp = mock(HttpResponse.class);
        when(srvErrResp.statusCode()).thenReturn(500);
        when(srvErrResp.body()).thenReturn("server error");

        ReflectionTestUtils.setField(whatsAppService, "httpClient", httpMock);
        ReflectionTestUtils.setField(whatsAppService, "provider", "twilio");
        ReflectionTestUtils.setField(whatsAppService, "twilioAccountSid", "ACtest");
        ReflectionTestUtils.setField(whatsAppService, "twilioAuthToken", "tok");
        ReflectionTestUtils.setField(whatsAppService, "twilioFromNumber", "whatsapp:+14155238886");
        ReflectionTestUtils.setField(whatsAppService, "twilioContentSid", "");
        ReflectionTestUtils.setField(whatsAppService, "publicBaseUrl", "https://api.pulsecare.test///");

        PaymentSuccessEvent sparseEvent = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@test.com", "Pat", "", null, "INR",
                "pay_1", "order_1", Instant.now(), null, " ");

        when(httpMock.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(okResp);
        assertThat(whatsAppService.sendPaymentReceipt(sparseEvent)).isTrue();

        // SMS disabled / null event
        ReflectionTestUtils.setField(whatsAppService, "smsEnabled", false);
        assertThat(whatsAppService.sendSmsReceipt(sparseEvent)).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "smsEnabled", true);
        assertThat(whatsAppService.sendSmsReceipt(null)).isFalse();

        // Missing auth or sender or sandbox number
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", null);
        ReflectionTestUtils.setField(whatsAppService, "twilioMessagingServiceSid", "");
        assertThat(whatsAppService.sendSmsReceipt(sparseEvent)).isFalse();

        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", "");
        assertThat(whatsAppService.sendSmsReceipt(sparseEvent)).isFalse();

        // SMS falls back cleanly to twilioFromNumber when it is a non-sandbox number (e.g. +17372212163)
        ReflectionTestUtils.setField(whatsAppService, "twilioFromNumber", " whatsapp:+17372212163 ");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "Fallback From Number")).isTrue();
        ReflectionTestUtils.setField(whatsAppService, "twilioFromNumber", "whatsapp:+14155238886");

        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", "whatsapp:+14155238886");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "Hello")).isFalse();

        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", "whatsapp:+15551234567");
        ReflectionTestUtils.setField(whatsAppService, "twilioMessagingServiceSid", null);
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsTemplateBody", null);
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", null)).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsTemplateBody", "   ");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "   ")).isFalse();

        // SMS via Trial predefined template-body override
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsTemplateBody", "sms_appointment_reminders");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", null)).isTrue();
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsTemplateBody", "");

        // SMS via From number: 201 OK, 400 Fail, 1xx Fail, Exception
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", "+15551234567");
        ReflectionTestUtils.setField(whatsAppService, "twilioMessagingServiceSid", " ");
        ReflectionTestUtils.setField(whatsAppService, "publicBaseUrl", null);
        assertThat(whatsAppService.sendSmsReceipt(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@test.com", "Pat", null, 50000L, "INR",
                "pay_2", "order_2", Instant.now(), "9330343891", null))).isTrue();
        ReflectionTestUtils.setField(whatsAppService, "publicBaseUrl", "   ");
        assertThat(whatsAppService.sendSmsReceipt(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@test.com", "Pat", "Dr. Rao", 50000L, "INR",
                "pay_3", "order_3", Instant.now(), "+919330343891", "11:00 AM"))).isTrue();

        // SMS via MessagingServiceSid (with blank twilioSmsFromNumber)
        ReflectionTestUtils.setField(whatsAppService, "twilioSmsFromNumber", "");
        ReflectionTestUtils.setField(whatsAppService, "twilioMessagingServiceSid", "MG12345");
        assertThat(whatsAppService.sendSmsViaTwilio("whatsapp:9330343891", "Test SMS")).isTrue();
        assertThat(whatsAppService.sendSmsViaTwilio(null, "Test SMS")).isTrue();

        HttpResponse<String> infoResp = mock(HttpResponse.class);
        when(infoResp.statusCode()).thenReturn(100);
        when(httpMock.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(errResp)
                .thenReturn(infoResp)
                .thenReturn(srvErrResp)
                .thenReturn(okResp)
                .thenThrow(new RuntimeException("network down"));
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "Fail 400")).isFalse();
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "Fail 100")).isFalse();
        assertThat(whatsAppService.sendPaymentReceipt(sparseEvent)).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "twilioContentSid", "HXb5b62575e6e4ff6129ad7c8efe1f983e");
        assertThat(whatsAppService.sendPaymentReceipt(sparseEvent)).isTrue();
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "Throws")).isFalse();

        ReflectionTestUtils.setField(whatsAppService, "twilioAuthToken", "");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "No auth")).isFalse();
        ReflectionTestUtils.setField(whatsAppService, "twilioAccountSid", "");
        assertThat(whatsAppService.sendSmsViaTwilio("9330343891", "No sid")).isFalse();
    }
}

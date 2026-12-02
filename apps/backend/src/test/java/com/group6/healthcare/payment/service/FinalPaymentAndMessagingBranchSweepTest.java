package com.group6.healthcare.payment.service;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.controller.PaymentController;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentOutbox;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.razorpay.PaymentClient;
import com.razorpay.RazorpayClient;
import com.razorpay.Refund;
import jakarta.mail.internet.MimeMessage;
import org.apache.kafka.clients.producer.RecordMetadata;
import org.apache.kafka.common.TopicPartition;
import org.json.JSONObject;
import org.junit.jupiter.api.Test;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.test.util.ReflectionTestUtils;

import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalPaymentAndMessagingBranchSweepTest {

    @SuppressWarnings("unchecked")
    @Test
    void coversWhatsAppDispatchMetaTwilioFallbackAndTemplateBranches() throws Exception {
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        HttpClient http = mock(HttpClient.class);
        ReflectionTestUtils.setField(wa, "httpClient", http);
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);

        PaymentSuccessEvent event = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "Pat", "Dr. A",
                50000L, "INR", "pay_1", "order_1", Instant.now(), "9876543210", "");

        HttpResponse<String> okResp = mock(HttpResponse.class);
        when(okResp.statusCode()).thenReturn(200);
        when(okResp.body()).thenReturn("{}");

        HttpResponse<String> blockedResp = mock(HttpResponse.class);
        when(blockedResp.statusCode()).thenReturn(403);
        when(blockedResp.body()).thenReturn("socialweb blocked");

        HttpResponse<String> windowResp = mock(HttpResponse.class);
        when(windowResp.statusCode()).thenReturn(400);
        when(windowResp.body()).thenReturn("error 131047 outside 24 hours");

        HttpResponse<String> errResp = mock(HttpResponse.class);
        when(errResp.statusCode()).thenReturn(500);
        when(errResp.body()).thenReturn("internal err");

        // 1. provider=meta, only meta blank variants then valid
        ReflectionTestUtils.setField(wa, "provider", "meta");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "  ");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "AC1");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", " ");
        assertFalse(wa.sendPaymentReceipt(event));

        // 2. provider=meta, Meta 200 OK
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "12345");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(event));

        // 3. provider=meta, Meta 403 socialweb -> fallback Twilio 200 OK
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "auth");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+14155238886");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "HX123");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(blockedResp)
                .thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(event));

        // 4. Meta 131047 -> sendMetaTemplate 200 then 500
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(windowResp)
                .thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(event));

        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(windowResp)
                .thenReturn(errResp)
                .thenReturn(errResp);
        assertFalse(wa.sendPaymentReceipt(event));

        // 5. provider=twilio, Twilio 200 OK with whatsapp: prefix, then Twilio fail -> fallback Meta
        ReflectionTestUtils.setField(wa, "provider", "twilio");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "whatsapp:+14155238886");
        PaymentSuccessEvent waPrefixed = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "Pat", "Dr. A",
                50000L, "INR", "pay_1", "order_1", Instant.now(), "whatsapp:9876543210", "10:00 AM");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(waPrefixed));

        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(errResp)
                .thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(waPrefixed));

        ReflectionTestUtils.setField(wa, "metaAccessToken", "");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(errResp);
        assertFalse(wa.sendPaymentReceipt(waPrefixed));

        // 6. provider="auto" -> hasMeta & fallback to Twilio, then Twilio-only
        ReflectionTestUtils.setField(wa, "provider", "auto");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class)))
                .thenReturn(errResp)
                .thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(event));

        ReflectionTestUtils.setField(wa, "metaAccessToken", "");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(okResp);
        assertTrue(wa.sendPaymentReceipt(event));

        // 7. Direct reflection call to sendViaTwilio with missing body vs Body fallback vs blank credentials
        ReflectionTestUtils.setField(wa, "twilioContentSid", null);
        assertFalse((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "whatsapp:+9199", "  "));
        assertFalse((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "whatsapp:+9199", (String) null));
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(okResp);
        assertTrue((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "whatsapp:+9199", "hi"));
        ReflectionTestUtils.setField(wa, "twilioAccountSid", " ");
        assertFalse((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+9199", "hi"));
    }

    @Test
    void coversPaymentServiceReceiptEmailOutboxMinioRefundAndControllersBranches() throws Exception {
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PdfReceiptGeneratorService pdfGen = new PdfReceiptGeneratorService();
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);

        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfGen, null);
        ReflectionTestUtils.setField(paySvc, "appointmentRepository", apptRepo);
        ReflectionTestUtils.setField(paySvc, "slotRepository", slotRepo);
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_live_abc");
        ReflectionTestUtils.setField(paySvc, "razorpayKeySecret", "live_sec");
        ReflectionTestUtils.setField(paySvc, "activeProfile", "prod");

        // Dynamic config & setCredentials null/test paths without inline mockMaker
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", -999L);
        paySvc.setCredentials(null, "sec");
        paySvc.setCredentials("rzp_test_key", "sec");
        paySvc.setCredentials("rzp_live_1", null);

        // createOrder with user having blank phone
        UUID uid = UUID.randomUUID();
        User uBlankPhone = User.builder().id(uid).email("u@e.com").fullName("Pat").phone(" ").build();
        when(userRepo.findById(uid)).thenReturn(Optional.of(uBlankPhone));
        when(poRepo.save(any())).thenAnswer(inv -> {
            PaymentOrder o = inv.getArgument(0);
            if (o.getId() == null) o.setId(UUID.randomUUID());
            return o;
        });
        assertNotNull(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, null, null, null, null, null), uid));

        // verifyPayment edge checks
        assertThrows(IllegalArgumentException.class, () -> paySvc.verifyPayment(null));
        assertThrows(IllegalArgumentException.class, () -> paySvc.verifyPayment(new VerifyPaymentRequest(" ", "p", "s")));
        PaymentOrder liveOrder = PaymentOrder.builder()
                .id(UUID.randomUUID()).patientId(uid).doctorId(UUID.randomUUID())
                .razorpayOrderId("order_live_1").amountPaise(50000L).currency("INR")
                .status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_1")).thenReturn(Optional.of(liveOrder));
        assertThrows(IllegalArgumentException.class,
                () -> paySvc.verifyPayment(new VerifyPaymentRequest("order_live_1", "pay_x", " ")));

        // getReceiptPdf missing order
        when(poRepo.findByRazorpayOrderId("missing_order")).thenReturn(Optional.empty());
        assertThrows(IllegalArgumentException.class, () -> paySvc.getReceiptPdf("missing_order"));

        // getReceiptPdfByAppointmentId fallback branches (doctorId/patientId/slotId present/null, slotAt null, user null)
        UUID apptId1 = UUID.randomUUID();
        Appointment bareAppt = Appointment.builder().id(apptId1).build();
        bareAppt.setCreatedAt(null);
        when(poRepo.findByAppointmentId(apptId1)).thenReturn(Optional.empty());
        when(apptRepo.findById(apptId1)).thenReturn(Optional.of(bareAppt));
        assertNotNull(paySvc.getReceiptPdfByAppointmentId(apptId1));

        UUID apptId2 = UUID.randomUUID();
        UUID dId = UUID.randomUUID();
        UUID pId = UUID.randomUUID();
        UUID sId = UUID.randomUUID();
        Appointment fullAppt = Appointment.builder().id(apptId2).doctorId(dId).patientId(pId).slotId(sId).build();
        fullAppt.setCreatedAt(OffsetDateTime.now());
        when(poRepo.findByAppointmentId(apptId2)).thenReturn(Optional.empty());
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(fullAppt));
        when(docRepo.findById(dId)).thenReturn(Optional.of(Doctor.builder().id(dId).fullName("A").build()));
        when(userRepo.findById(pId)).thenReturn(Optional.of(User.builder().id(pId).fullName("B").email("b@e.com").phone("  ").build()));
        when(slotRepo.findById(sId)).thenReturn(Optional.of(DoctorSlot.builder().id(sId).slotAt(null).build()));
        assertNotNull(paySvc.getReceiptPdfByAppointmentId(apptId2));

        // PaymentReceiptEmailService branches
        JavaMailSender mailSender = mock(JavaMailSender.class);
        MimeMessage mimeMsg = mock(MimeMessage.class);
        when(mailSender.createMimeMessage()).thenReturn(mimeMsg);
        PaymentReceiptEmailService emailSvc = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(emailSvc, "pdfGeneratorService", pdfGen);
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "smtp@e.com");
        ReflectionTestUtils.setField(emailSvc, "mailPassword", "");
        emailSvc.init();
        ReflectionTestUtils.setField(emailSvc, "mailPassword", "pass");
        emailSvc.init();
        ReflectionTestUtils.setField(emailSvc, "mailUsername", " ");
        ReflectionTestUtils.setField(emailSvc, "mailFrom", "");
        ReflectionTestUtils.setField(emailSvc, "auditService", null);
        WhatsAppNotificationService throwingWa = mock(WhatsAppNotificationService.class);
        when(throwingWa.sendPaymentReceipt(any())).thenThrow(new RuntimeException("wa down"));
        ReflectionTestUtils.setField(emailSvc, "whatsAppService", throwingWa);

        PaymentSuccessEvent nullNames = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", null, null, 50000L, "INR", "pay_e1", "order_test_1", Instant.now(), "+9199", null);
        emailSvc.onPaymentSuccess(nullNames);

        ReflectionTestUtils.setField(emailSvc, "mailUsername", "smtp@e.com");
        ReflectionTestUtils.invokeMethod(emailSvc, "sendEmailReceipt", nullNames, new byte[0]);
        ReflectionTestUtils.invokeMethod(emailSvc, "sendEmailReceipt", nullNames, (byte[]) null);

        // MinioStorageService branches
        MinioStorageService minio = new MinioStorageService();
        ReflectionTestUtils.setField(minio, "enabled", true);
        assertEquals("/api/v1/payments/receipt/o1/pdf", minio.uploadReceiptPdf("o1", null));
        assertEquals("/api/v1/payments/receipt/o1/pdf", minio.uploadReceiptPdf("o1", new byte[0]));
        @SuppressWarnings("unchecked")
        HttpClient minioHttp = mock(HttpClient.class);
        ReflectionTestUtils.setField(minio, "httpClient", minioHttp);
        @SuppressWarnings("unchecked")
        HttpResponse<String> failHttp = mock(HttpResponse.class);
        when(failHttp.statusCode()).thenReturn(500);
        when(failHttp.body()).thenReturn("err");
        when(minioHttp.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(failHttp);
        assertEquals("/api/v1/payments/receipt/o2/pdf", minio.uploadReceiptPdf("o2", new byte[]{1, 2}));

        // OutboxPublisherService branches
        PaymentOutboxRepository outboxRepo = mock(PaymentOutboxRepository.class);
        NotificationAuditService auditSvc = mock(NotificationAuditService.class);
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafkaTmpl = mock(KafkaTemplate.class);
        OutboxPublisherService outboxSvc = new OutboxPublisherService(outboxRepo, new com.fasterxml.jackson.databind.ObjectMapper(), auditSvc);
        ReflectionTestUtils.setField(outboxSvc, "emailService", emailSvc);
        ReflectionTestUtils.setField(outboxSvc, "kafkaTemplate", kafkaTmpl);

        String eventJson = new com.fasterxml.jackson.databind.ObjectMapper()
                .registerModule(new com.fasterxml.jackson.datatype.jsr310.JavaTimeModule()).writeValueAsString(nullNames);
        PaymentOutbox rec1 = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o_out1")
                .eventType("PAYMENT_SUCCESS").payload(eventJson)
                .status(PaymentOutbox.Status.PENDING).retryCount(0).build();
        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(rec1));
        CompletableFuture<SendResult<String, PaymentSuccessEvent>> futNullMeta = CompletableFuture.completedFuture(new SendResult<>(null, null));
        when(kafkaTmpl.send(any(), any(), any())).thenReturn(futNullMeta);
        outboxSvc.publishPending();

        PaymentOutbox rec2 = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o_out2")
                .eventType("PAYMENT_SUCCESS").payload(rec1.getPayload()).status(PaymentOutbox.Status.PENDING).retryCount(0).build();
        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(rec2));
        RecordMetadata meta = new RecordMetadata(new TopicPartition(KafkaPaymentConfig.PAYMENT_RECEIPT_TOPIC, 1), 0L, 5, 0L, 0, 0);
        when(kafkaTmpl.send(any(), any(), any())).thenReturn(CompletableFuture.completedFuture(new SendResult<>(null, meta)));
        outboxSvc.publishPending();

        ReflectionTestUtils.invokeMethod(outboxSvc, "handlePublishFailure", rec1, nullNames, new RuntimeException("broker down"));

        // RefundService branches
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        PaymentService mockPaySvc = mock(PaymentService.class);
        RefundService refundSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refRepo, auditSvc, mockPaySvc);
        assertEquals(RefundTier.FREE_CONSULTATION, refundSvc.calculateRefund(null, null, null).tier());
        assertEquals(RefundTier.FREE_CONSULTATION, refundSvc.calculateRefund(null, PaymentOrder.builder().amountPaise(null).build(), null).tier());

        UUID missingAppt = UUID.randomUUID();
        when(apptRepo.findById(missingAppt)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> refundSvc.getRefundPreview(missingAppt, uid, null));
        assertThrows(ResourceNotFoundException.class, () -> refundSvc.processCancelAndRefund(missingAppt, uid, null));

        Appointment noShowAppt = Appointment.builder().id(apptId1).patientId(uid).doctorId(dId).slotId(sId).status(AppointmentStatus.NO_SHOW).build();
        when(apptRepo.findById(apptId1)).thenReturn(Optional.of(noShowAppt));
        assertFalse(refundSvc.getRefundPreview(apptId1, UUID.randomUUID() == null ? null : uid, null).canCancel());
        Appointment completedAppt = Appointment.builder().id(apptId1).patientId(uid).doctorId(dId).slotId(sId).status(AppointmentStatus.COMPLETED).build();
        when(apptRepo.findById(apptId1)).thenReturn(Optional.of(completedAppt));
        assertFalse(refundSvc.getRefundPreview(apptId1, uid, null).canCancel());

        // Non-refundable paid order (< 6 hours) hits L332 NON_REFUNDABLE
        Appointment bookAppt = Appointment.builder().id(apptId2).patientId(uid).doctorId(dId).slotId(sId).status(AppointmentStatus.BOOKED).build();
        DoctorSlot nearSlot = DoctorSlot.builder().id(sId).slotAt(OffsetDateTime.now().plusHours(1)).build();
        PaymentOrder paidOrder = PaymentOrder.builder().id(UUID.randomUUID()).patientId(uid).doctorId(dId).appointmentId(apptId2)
                .razorpayOrderId("ord_nr").razorpayPaymentId("pay_live_1").amountPaise(50000L).status(PaymentOrder.Status.PAID).build();
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(bookAppt));
        when(slotRepo.findById(sId)).thenReturn(Optional.of(nearSlot));
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId2)).thenReturn(Optional.of(paidOrder));
        assertEquals("NON_REFUNDABLE", refundSvc.processCancelAndRefund(apptId2, uid, null).refundStatus());

        // Live refund with activeClient=null vs activeClient returning Refund without status field
        Appointment farAppt = Appointment.builder().id(apptId2).patientId(uid).doctorId(dId).slotId(sId).status(AppointmentStatus.BOOKED).build();
        DoctorSlot farSlot = DoctorSlot.builder().id(sId).slotAt(OffsetDateTime.now().plusHours(48)).build();
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(farAppt));
        when(slotRepo.findById(sId)).thenReturn(Optional.of(farSlot));
        when(mockPaySvc.getRazorpayClient()).thenReturn(null);
        assertNotNull(refundSvc.processCancelAndRefund(apptId2, uid, null));

        farAppt.setStatus(AppointmentStatus.BOOKED);
        RazorpayClient rzp = mock(RazorpayClient.class);
        PaymentClient pc = mock(PaymentClient.class);
        rzp.payments = pc;
        Refund rzpRefundNoStatus = new Refund(new JSONObject().put("id", "rfnd_live_nostat"));
        when(pc.refund(any(String.class), any(JSONObject.class))).thenReturn(rzpRefundNoStatus);
        when(mockPaySvc.getRazorpayClient()).thenReturn(rzp);
        assertEquals("PROCESSED", refundSvc.processCancelAndRefund(apptId2, uid, null).refundStatus());

        farAppt.setStatus(AppointmentStatus.BOOKED);
        Refund rzpRefundNullStatus = mock(Refund.class);
        when(rzpRefundNullStatus.get("id")).thenReturn("rfnd_live_nullstat");
        when(rzpRefundNullStatus.has("status")).thenReturn(true);
        when(rzpRefundNullStatus.get("status")).thenReturn(null);
        when(pc.refund(any(String.class), any(JSONObject.class))).thenReturn(rzpRefundNullStatus);
        assertEquals("PROCESSED", refundSvc.processCancelAndRefund(apptId2, uid, null).refundStatus());

        // PaymentController & PaymentTestbenchController null/missing branches
        PaymentController payCtrl = new PaymentController(paySvc, auditSvc, refundSvc);
        assertThrows(IllegalArgumentException.class, () -> payCtrl.getOrderById("missing"));
        AppUserPrincipal princ = new AppUserPrincipal(uid, "u@e.com", "pw", "PATIENT", true);
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(completedAppt));
        assertNotNull(payCtrl.getRefundPreview(princ, apptId2, 10.0));
        when(apptRepo.findById(apptId2)).thenReturn(Optional.of(farAppt));
        farAppt.setStatus(AppointmentStatus.BOOKED);
        assertNotNull(payCtrl.cancelAndRefund(princ, apptId2, null));
        when(refRepo.findByAppointmentId(missingAppt)).thenReturn(Optional.empty());
        assertEquals("No refund record found", payCtrl.getRefundStatus(missingAppt).getBody().message());

        PaymentTestbenchController tb = new PaymentTestbenchController(paySvc, poRepo, userRepo, docRepo, apptRepo, mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp");
        ReflectionTestUtils.setField(tb, "mailUsername", "u");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "1");
        ReflectionTestUtils.setField(tb, "twilioFrom", "2");
        when(mockPaySvc.createOrder(any(), any())).thenReturn(new com.group6.healthcare.payment.dto.CreatePaymentOrderResponse(
                UUID.randomUUID(), "order_tb_1", 50000L, "INR", "rzp", "rcpt", "CREATED"));
        when(mockPaySvc.getRazorpayKeySecret()).thenReturn("sec");
        when(mockPaySvc.computeHmacSha256(any(), any())).thenReturn("sig");
        when(mockPaySvc.verifyPayment(any())).thenReturn(new com.group6.healthcare.payment.dto.VerifyPaymentResponse("PAID", "order_tb_1", "pay", UUID.randomUUID()));
        when(mockPaySvc.getReceiptPdf("order_tb_1")).thenReturn(null);
        PaymentTestbenchController tb2 = new PaymentTestbenchController(mockPaySvc, poRepo, userRepo, docRepo, apptRepo, mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb2, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb2, "mailHost", "smtp");
        ReflectionTestUtils.setField(tb2, "mailUsername", "u");
        ReflectionTestUtils.setField(tb2, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb2, "metaPhoneId", "1");
        ReflectionTestUtils.setField(tb2, "twilioFrom", "2");
        assertNotNull(tb2.simulatePayment(new PaymentTestbenchController.SimulatePaymentInput(null, " ", " ", " ", null, " ")));
        assertNotNull(tb2.simulatePayment(new PaymentTestbenchController.SimulatePaymentInput(25000L, "Pat", "p@e.com", "+91", "Dr. X", "10 AM")));
        when(mockPaySvc.getRazorpayKeySecret()).thenReturn(" ");
        Map<String, Object> health = tb2.checkAllApis().getBody().data();
        assertNotNull(health);

        doThrow(new RuntimeException("mail down")).when(mailSender).send(any(MimeMessage.class));
        emailSvc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "pay_err1", "order_test_err1", Instant.now(), "+9199", "10 AM"));
    }

    @Test
    void coversPaymentServiceRazorpayClientInitCatchBlocks(@org.junit.jupiter.api.io.TempDir java.nio.file.Path tempDir) throws Exception {
        PaymentService paySvc = org.mockito.Mockito.spy(new PaymentService(
                mock(PaymentOrderRepository.class), mock(UserRepository.class),
                mock(DoctorRepository.class), new PdfReceiptGeneratorService(),
                new PaymentReceiptEmailService()));
        doThrow(new com.razorpay.RazorpayException("init boom"))
                .when(paySvc).createRazorpayClient(org.mockito.ArgumentMatchers.anyString(), org.mockito.ArgumentMatchers.anyString());
        java.io.File validYml = tempDir.resolve("rzp.yml").toFile();
        java.nio.file.Files.writeString(validYml.toPath(), "razorpay:\n  key-id: rzp_err_1\n  key-secret: sec_err_1\n");
        paySvc.refreshCredentialsFromFiles(new java.io.File[] { validYml }, new java.io.File[0]);
        paySvc.setCredentials("rzp_live_err", "sec");
    }
}

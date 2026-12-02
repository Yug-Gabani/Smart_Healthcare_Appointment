package com.group6.healthcare.payment;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.HealthcareApplication;
import com.group6.healthcare.auth.dto.LoginRequest;
import com.group6.healthcare.auth.dto.RegisterRequest;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.AuthService;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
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
import com.group6.healthcare.payment.service.MinioStorageService;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.OutboxPublisherService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import com.group6.healthcare.pharmacy.dto.PharmacyCheckoutRequest;
import com.group6.healthcare.pharmacy.dto.VerifyPharmacyPaymentRequest;
import com.group6.healthcare.pharmacy.entity.CommerceOrderStatus;
import com.group6.healthcare.pharmacy.entity.CommercePaymentStatus;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.PharmacyCart;
import com.group6.healthcare.pharmacy.entity.PharmacyCartItem;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrder;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrderItem;
import com.group6.healthcare.pharmacy.repository.MedicineRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartItemRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCommerceOrderRepository;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.pharmacy.service.PharmacyInvoicePdfService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.razorpay.Order;
import com.razorpay.OrderClient;
import com.razorpay.PaymentClient;
import com.razorpay.RazorpayClient;
import com.razorpay.Refund;
import jakarta.mail.internet.MimeMessage;
import org.apache.kafka.clients.producer.ProducerRecord;
import org.flywaydb.core.Flyway;
import org.json.JSONObject;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.io.IOException;
import java.net.http.HttpClient;
import java.net.http.HttpResponse;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class FinalBackendLineBranchSweep5Test {

    @Test
    void paymentServiceOutboxTestbenchAndPdfsFullBranches() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PdfReceiptGeneratorService realPdf = new PdfReceiptGeneratorService();
        PaymentReceiptEmailService emailSvc = mock(PaymentReceiptEmailService.class);

        when(poRepo.save(any())).thenAnswer(inv -> {
            PaymentOrder o = inv.getArgument(0);
            if (o.getId() == null) o.setId(UUID.randomUUID());
            return o;
        });

        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, realPdf, emailSvc);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "test");
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_mock_1");
        paySvc.refreshCredentialsIfChanged();
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_live_1");
        ReflectionTestUtils.setField(paySvc, "activeProfile", null);
        paySvc.setCredentials("rzp_test_key", "secret_1");

        // createOrder with authUserId resolved, blank patient details, slotTime blank & non-blank, RazorpayClient mocked
        RazorpayClient rzpMock = mock(RazorpayClient.class);
        OrderClient orderClient = mock(OrderClient.class);
        PaymentClient paymentClient = mock(PaymentClient.class);
        ReflectionTestUtils.setField(rzpMock, "orders", orderClient);
        ReflectionTestUtils.setField(rzpMock, "payments", paymentClient);
        Order rzpOrder = mock(Order.class);
        when(rzpOrder.get("id")).thenReturn("order_rzp_ok");
        when(orderClient.create(any(JSONObject.class))).thenReturn(rzpOrder);
        ReflectionTestUtils.setField(paySvc, "dynamicRazorpayClient", rzpMock);

        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder()
                .id(patId).fullName("Priya").email("p@e.com").phone("+9198").build()));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder()
                .id(docId).fullName("Desai").specialty("Derm").build()));

        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, " ", "", null, docId, null, apptId, " "), patId)
                .razorpayOrderId()).isEqualTo("order_rzp_ok");

        when(userRepo.findById(patId)).thenReturn(Optional.empty());
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, null, null, null, null, null, null, null), patId)
                .razorpayOrderId()).isEqualTo("order_rzp_ok");

        when(orderClient.create(any(JSONObject.class))).thenThrow(new RuntimeException("rzp timeout"));
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, "N", "e@x.com", "99", docId, patId, apptId, "5 PM"), null)
                .razorpayOrderId()).startsWith("order_sim_");

        // verifyPayment test prefixes (order_sb_, order_test_, order_sim_, idempotent PAID, replay same order, signature valid/invalid/test modes)
        for (String pfx : List.of("order_sb_1", "order_test_1", "order_sim_1")) {
            when(poRepo.findByRazorpayOrderIdForUpdate(pfx)).thenReturn(Optional.empty());
            assertThat(paySvc.verifyPayment(new VerifyPaymentRequest(pfx, "pay_x", "sig_x")).status()).isEqualTo("PAID");
        }

        PaymentOrder alreadyPaid = PaymentOrder.builder().id(UUID.randomUUID()).razorpayOrderId("order_done")
                .razorpayPaymentId("pay_done").amountPaise(500L).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_done")).thenReturn(Optional.of(alreadyPaid));
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_done", "pay_done", "sig")).status()).isEqualTo("PAID");

        PaymentOrder createdLive = PaymentOrder.builder().id(UUID.randomUUID()).razorpayOrderId("order_live_c")
                .amountPaise(500L).currency("INR").status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_c")).thenReturn(Optional.of(createdLive));
        when(poRepo.findByRazorpayPaymentId("pay_same_ord")).thenReturn(Optional.of(createdLive));
        paySvc.setCredentials("rzp_test_key", "secret_1");
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_live_c", "pay_same_ord", "sandbox_signature")).status())
                .isEqualTo("PAID");

        createdLive.setStatus(PaymentOrder.Status.CREATED);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "dev");
        ReflectionTestUtils.setField(paySvc, "activeKeyId", "rzp_live_9");
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_live_9");
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_live_c", "pay_dev", "sandbox_signature")).status())
                .isEqualTo("PAID");

        createdLive.setStatus(PaymentOrder.Status.CREATED);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "prod");
        ReflectionTestUtils.setField(paySvc, "activeKeyId", "rzp_placeholder");
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_placeholder");
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_live_c", "pay_ph", "test_signature")).status())
                .isEqualTo("PAID");

        createdLive.setStatus(PaymentOrder.Status.CREATED);
        ReflectionTestUtils.setField(paySvc, "activeKeyId", "rzp_live_9");
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", "rzp_live_9");
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_live_c", "pay_sim_9", "sandbox_signature")).status())
                .isEqualTo("PAID");

        // getReceiptPdfByAppointmentId all missing/null branches
        when(poRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).isNotEmpty(); // apptRepo null -> default strings
        ReflectionTestUtils.setField(paySvc, "appointmentRepository", apptRepo);
        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).isNotEmpty();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(Appointment.builder().id(apptId).createdAt(null).build()));
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).isNotEmpty();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(Appointment.builder()
                .id(apptId).doctorId(docId).patientId(patId).slotId(slotId).createdAt(OffsetDateTime.now()).build()));
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).isNotEmpty(); // slotRepo null + doc/user empty

        // publishPaymentSuccess with kafkaTemplate success & emailService null
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafkaTpl = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(paySvc, "kafkaTemplate", kafkaTpl);
        ReflectionTestUtils.setField(paySvc, "emailService", null);
        ReflectionTestUtils.invokeMethod(paySvc, "publishPaymentSuccess", createdLive);
        doThrow(new RuntimeException("kafka err")).when(kafkaTpl).send(anyString(), anyString(), any());
        ReflectionTestUtils.invokeMethod(paySvc, "publishPaymentSuccess", createdLive);

        // PdfReceiptGeneratorService catch 234-235 + null field combos
        assertThatThrownBy(() -> realPdf.generateReceiptPdf(new PaymentSuccessEvent(
                apptId, null, null, null, null, null, null, "ord_err", null, null, null)))
                .isInstanceOf(RuntimeException.class);
        assertThat(realPdf.generateReceiptPdf(new PaymentSuccessEvent(
                apptId, null, null, null, 0L, null, null, null, null, null, null))).isNotEmpty();

        // PharmacyInvoicePdfService catch 324-325 + empty items
        PharmacyInvoicePdfService invPdf = new PharmacyInvoicePdfService();
        PharmacyCommerceOrder throwingOrder = mock(PharmacyCommerceOrder.class);
        when(throwingOrder.getOrderNumber()).thenReturn("PC-ERR");
        when(throwingOrder.getItems()).thenThrow(new RuntimeException("pdf boom"));
        assertThatThrownBy(() -> invPdf.generateInvoicePdf(throwingOrder)).isInstanceOf(RuntimeException.class);
        assertThat(invPdf.generateInvoicePdf(PharmacyCommerceOrder.builder()
                .orderNumber(null).items(new ArrayList<>()).discountPaise(100L).deliveryFeePaise(500L).build())).isNotEmpty();

        // WhatsAppNotificationService remaining config combinations & HTTP statuses
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        HttpClient httpMock = mock(HttpClient.class);
        ReflectionTestUtils.setField(wa, "httpClient", httpMock);
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        PaymentSuccessEvent waEvt = new PaymentSuccessEvent(
                apptId, "u@e.com", "P", "D", 100L, "INR", "p", "o", Instant.now(), "whatsapp:9876543210", "3 PM");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r403NoSocial = mock(HttpResponse.class);
        when(r403NoSocial.statusCode()).thenReturn(403);
        when(r403NoSocial.body()).thenReturn("forbidden");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r24hr = mock(HttpResponse.class);
        when(r24hr.statusCode()).thenReturn(400);
        when(r24hr.body()).thenReturn("outside 24 hours window");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r400 = mock(HttpResponse.class);
        when(r400.statusCode()).thenReturn(400);
        when(r400.body()).thenReturn("bad req");

        ReflectionTestUtils.setField(wa, "provider", "meta");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "pid");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "");
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r403NoSocial);
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r24hr, r400);
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();

        ReflectionTestUtils.setField(wa, "provider", "twilio");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "sid");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "auth");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+1415");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "H1");
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r400, r400);
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();

        ReflectionTestUtils.setField(wa, "provider", "other");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "");
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();
        ReflectionTestUtils.setField(wa, "twilioContentSid", " ");
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();

        // PaymentReceiptEmailService line 96 + null audit/minio/whatsapp/mailUsername/mailPassword + accessors
        PaymentReceiptEmailService pre = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(pre, "mailUsername", "");
        ReflectionTestUtils.setField(pre, "mailPassword", "");
        pre.init();
        ReflectionTestUtils.setField(pre, "mailUsername", "a@b.com");
        pre.init(); // password still blank
        ReflectionTestUtils.setField(pre, "pdfGeneratorService", realPdf);
        ReflectionTestUtils.setField(pre, "mailSender", null);
        pre.onPaymentSuccess(waEvt); // line 96 (redisTemplate null) + mailSender/audit/whatsApp null
        pre.onPaymentSuccess(waEvt); // line 96 duplicate skip
        assertThat(pre.getReceivedEvents()).hasSize(1);
        assertThat(pre.getProcessedPayments()).contains("p");
        pre.onDeadLetterEvent(waEvt); // auditService null

        StringRedisTemplate rtErr = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> vOpsErr = mock(ValueOperations.class);
        when(rtErr.opsForValue()).thenReturn(vOpsErr);
        when(vOpsErr.setIfAbsent(anyString(), anyString(), any())).thenThrow(new RuntimeException("redis err"));
        ReflectionTestUtils.setField(pre, "redisTemplate", rtErr);
        pre.onPaymentSuccess(new PaymentSuccessEvent(apptId, "u@e.com", null, null, 0L, "INR", "p2", "order_sb_2", Instant.now(), "99", null));

        JavaMailSender jmsMock = mock(JavaMailSender.class);
        when(jmsMock.createMimeMessage()).thenReturn(new JavaMailSenderImpl().createMimeMessage());
        ReflectionTestUtils.setField(pre, "mailSender", jmsMock);
        ReflectionTestUtils.setField(pre, "mailPassword", "pw");
        doThrow(new RuntimeException("smtp")).when(jmsMock).send(any(MimeMessage.class));
        for (String simOrd : List.of("order_sim_a", "order_sb_a", "order_free_a", "order_test_a")) {
            pre.onPaymentSuccess(new PaymentSuccessEvent(apptId, "u@e.com", "P", "D", 100L, "INR", "pay_" + simOrd, simOrd, Instant.now(), "99", "T"));
        }

        // PaymentTestbenchController line 210 (jdbcTemplate null) + DEGRADED + blank secret
        PaymentTestbenchController tb = new PaymentTestbenchController(paySvc, poRepo, userRepo, docRepo, apptRepo, mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp.gmail.com");
        ReflectionTestUtils.setField(tb, "mailPort", 587);
        ReflectionTestUtils.setField(tb, "mailUsername", "");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "");
        ReflectionTestUtils.setField(tb, "twilioFrom", "");
        ReflectionTestUtils.setField(tb, "jdbcTemplate", null);
        assertThat(tb.checkAllApis().getStatusCode().value()).isEqualTo(200);
        JdbcTemplate jdbcErr = mock(JdbcTemplate.class);
        when(jdbcErr.queryForObject("SELECT 1", Integer.class)).thenThrow(new RuntimeException("db err"));
        ReflectionTestUtils.setField(tb, "jdbcTemplate", jdbcErr);
        ReflectionTestUtils.setField(paySvc, "activeKeySecret", "");
        ReflectionTestUtils.setField(paySvc, "razorpayKeySecret", "");
        assertThat(tb.checkAllApis().getStatusCode().value()).isEqualTo(200);

        // OutboxPublisherService null metadata & null future & emailService null
        PaymentOutboxRepository outRepo = mock(PaymentOutboxRepository.class);
        when(outRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        OutboxPublisherService ops = new OutboxPublisherService(outRepo, new ObjectMapper().findAndRegisterModules(), mock(NotificationAuditService.class));
        String evtJson = new ObjectMapper().findAndRegisterModules().writeValueAsString(waEvt);
        PaymentOutbox o1 = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o1").payload(evtJson).status(PaymentOutbox.Status.PENDING).build();
        PaymentOutbox o2 = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o2").payload(evtJson).status(PaymentOutbox.Status.PENDING).build();
        PaymentOutbox o3 = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o3").payload(evtJson).status(PaymentOutbox.Status.PENDING).build();
        when(outRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(o1));
        ops.publishPending(); // emailService == null direct fallback

        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafkaOps = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(ops, "kafkaTemplate", kafkaOps);
        when(kafkaOps.send(anyString(), anyString(), any()))
                .thenReturn(CompletableFuture.completedFuture(new SendResult<>(new ProducerRecord<>("t", "k", waEvt), null)))
                .thenReturn(null);
        when(outRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(o2, o3));
        ops.publishPending();

        // RefundService line 407 + all processCancelAndRefund branches (live Razorpay refund, exception, no slot, no order)
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        RefundService refSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refRepo, mock(NotificationAuditService.class), paySvc);
        when(refRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.empty());
        assertThat(refSvc.getRefundDetails(apptId)).isEmpty();

        Appointment liveCancel = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).createdAt(OffsetDateTime.now()).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(liveCancel));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).slotAt(OffsetDateTime.now().plusHours(48)).build()));
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(
                PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).razorpayOrderId("ord_rzp")
                        .razorpayPaymentId("pay_live_99").amountPaise(50000L).status(PaymentOrder.Status.PAID).build()));
        Refund rzpRef = mock(Refund.class);
        when(rzpRef.get("id")).thenReturn("rfnd_live_1");
        when(rzpRef.has("status")).thenReturn(true);
        when(rzpRef.get("status")).thenReturn("processed");
        when(paymentClient.refund(anyString(), any(JSONObject.class))).thenReturn(rzpRef);
        assertThat(refSvc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest(" ", null)).tier()).isEqualTo(RefundTier.FULL_100);

        liveCancel.setStatus(AppointmentStatus.CONFIRMED);
        when(paymentClient.refund(anyString(), any(JSONObject.class))).thenThrow(new RuntimeException("rzp down"));
        assertThat(refSvc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("Travel", 14.0)).refundPercentage()).isEqualTo(50);

        liveCancel.setStatus(AppointmentStatus.CONFIRMED);
        when(slotRepo.findById(slotId)).thenReturn(Optional.empty());
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.empty());
        assertThat(refSvc.processCancelAndRefund(apptId, patId, null).refundStatus()).isEqualTo("PROCESSED");

        liveCancel.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> refSvc.processCancelAndRefund(apptId, patId, null)).isInstanceOf(BusinessRuleException.class);
    }

    @Test
    void pharmacyCommerceAuthAndHealthcareApplicationBranches() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID rxId = UUID.randomUUID();

        // 1. PharmacyCommerceOrderService all validation/checkout/verify branches
        PharmacyCommerceOrderRepository pcoRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCartItemRepository cartItemRepo = mock(PharmacyCartItemRepository.class);
        MedicineRepository medRepo = mock(MedicineRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PharmacyCommerceOrderService pcos = new PharmacyCommerceOrderService(
                pcoRepo, cartRepo, cartItemRepo, medRepo, userRepo, rxRepo, new PharmacyInvoicePdfService());

        User user = User.builder().id(patId).fullName("Pat").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(user));
        PharmacyCart cart = PharmacyCart.builder().id(UUID.randomUUID()).userId(patId).items(new ArrayList<>()).build();
        when(cartRepo.findByUserId(patId)).thenReturn(Optional.of(cart));
        PharmacyCheckoutRequest reqNoRx = new PharmacyCheckoutRequest("P", "99", "St", "C", "S", "123456", null, null, null);
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, reqNoRx)).isInstanceOf(IllegalArgumentException.class);

        Medicine inactive = Medicine.builder().id(UUID.randomUUID()).name("M1").active(false).stockQuantity(5).pricePaise(100L).build();
        cart.setItems(new ArrayList<>(List.of(PharmacyCartItem.builder().medicine(inactive).quantity(1).build())));
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, reqNoRx)).isInstanceOf(IllegalArgumentException.class);

        Medicine lowStock = Medicine.builder().id(UUID.randomUUID()).name("M2").active(true).stockQuantity(1).pricePaise(100L).build();
        cart.setItems(new ArrayList<>(List.of(PharmacyCartItem.builder().medicine(lowStock).quantity(5).build())));
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, reqNoRx)).isInstanceOf(IllegalArgumentException.class);

        Medicine rxMed = Medicine.builder().id(UUID.randomUUID()).name("M3").active(true).stockQuantity(10)
                .requiresPrescription(true).pricePaise(60000L).discountedPricePaise(55000L).build();
        cart.setItems(new ArrayList<>(List.of(PharmacyCartItem.builder().medicine(rxMed).quantity(1).build())));
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, reqNoRx)).isInstanceOf(IllegalArgumentException.class);

        when(rxRepo.findById(rxId)).thenReturn(Optional.of(Prescription.builder().id(rxId).patientId(UUID.randomUUID()).status(PrescriptionStatus.DRAFT).build()));
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, new PharmacyCheckoutRequest("P", "99", "St", "C", "S", "123456", rxId, null, null)))
                .isInstanceOf(IllegalArgumentException.class);
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(Prescription.builder().id(rxId).patientId(patId).status(PrescriptionStatus.DRAFT).build()));
        assertThatThrownBy(() -> pcos.createCheckoutOrder(patId, new PharmacyCheckoutRequest("P", "99", "St", "C", "S", "123456", rxId, null, null)))
                .isInstanceOf(IllegalArgumentException.class);

        when(rxRepo.findById(rxId)).thenReturn(Optional.of(Prescription.builder().id(rxId).patientId(patId).status(PrescriptionStatus.SIGNED).build()));
        when(pcoRepo.save(any())).thenAnswer(inv -> { PharmacyCommerceOrder o = inv.getArgument(0); if (o.getId() == null) o.setId(UUID.randomUUID()); return o; });
        ReflectionTestUtils.setField(pcos, "razorpayClient", null);
        assertThat(pcos.createCheckoutOrder(patId, new PharmacyCheckoutRequest("P", "99", "St", "C", "S", "123456", rxId, null, null))
                .razorpayOrderId()).startsWith("order_sim_pharm_");

        PharmacyCheckoutRequest forceNotes = new PharmacyCheckoutRequest("P", "99", "St", "C", "S", "123456", null, "[FORCE_BUY]", false);
        assertThat(pcos.createCheckoutOrder(patId, forceNotes).amountPaise()).isEqualTo(55000L);

        // verifyPayment edge cases (null med, missing med, null notifSvc, dev/mock/order_sim_ profiles)
        PharmacyCommerceOrder po = PharmacyCommerceOrder.builder().id(UUID.randomUUID()).userId(patId).orderNumber("O1")
                .razorpayOrderId("order_sim_x").paymentStatus(CommercePaymentStatus.PENDING).orderStatus(CommerceOrderStatus.PENDING_PAYMENT)
                .items(new ArrayList<>(List.of(
                        PharmacyCommerceOrderItem.builder().medicine(null).quantity(1).build(),
                        PharmacyCommerceOrderItem.builder().medicine(rxMed).quantity(1).build())))
                .build();
        when(pcoRepo.findByRazorpayOrderIdForUpdate("order_sim_x")).thenReturn(Optional.of(po));
        when(medRepo.findByIdForUpdate(rxMed.getId())).thenReturn(Optional.empty());
        ReflectionTestUtils.setField(pcos, "notificationService", null);
        assertThat(pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest("order_sim_x", "pay_sim_1", "sandbox_signature"))
                .paymentStatus()).isEqualTo("SUCCESS");
        assertThat(pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest("order_sim_x", "pay_sim_1", "sandbox_signature"))
                .orderStatus()).isEqualTo("PLACED");

        po.setPaymentStatus(CommercePaymentStatus.PENDING);
        ReflectionTestUtils.setField(pcos, "notificationService", mock(UserNotificationService.class));
        ReflectionTestUtils.setField(pcos, "activeProfile", "dev");
        assertThat(pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest("order_sim_x", "pay_1", "test_signature"))
                .paymentStatus()).isEqualTo("SUCCESS");

        // 2. AuthService, PasswordResetService, AuthEmailService remaining lines/branches
        RefreshTokenRepository rtRepo = mock(RefreshTokenRepository.class);
        PasswordEncoder pe = mock(PasswordEncoder.class);
        JwtService jwt = mock(JwtService.class);
        AuthRateLimitService limiter = new AuthRateLimitService();
        ReflectionTestUtils.setField(limiter, "loginMaxFailedAttempts", 5);
        ReflectionTestUtils.setField(limiter, "loginLockoutMinutes", 15);
        ReflectionTestUtils.setField(limiter, "loginIpMaxAttempts", 30);
        ReflectionTestUtils.setField(limiter, "loginIpWindowMinutes", 15);
        AuthService authSvc = new AuthService(userRepo, rtRepo, mock(DoctorRepository.class), pe, jwt, limiter);
        User deactivated = User.builder().id(patId).email("d@e.com").enabled(false).isDeleted(false).passwordHash("h").build();
        when(userRepo.findByEmailIgnoreCase("d@e.com")).thenReturn(Optional.of(deactivated));
        assertThatThrownBy(() -> authSvc.login(new LoginRequest("d@e.com", "pw"))).isInstanceOf(BadCredentialsException.class);
        deactivated.setEnabled(true);
        deactivated.setDeleted(true);
        assertThatThrownBy(() -> authSvc.login(new LoginRequest("d@e.com", "pw"))).isInstanceOf(BadCredentialsException.class);
        when(userRepo.existsByEmailIgnoreCase("newdoc@e.com")).thenReturn(false);
        when(pe.encode(anyString())).thenReturn("enc");
        when(userRepo.save(any())).thenAnswer(inv -> { User u = inv.getArgument(0); u.setId(patId); return u; });
        when(jwt.generateAccessToken(any())).thenReturn("acc");
        when(jwt.refreshTokenValidityDays()).thenReturn(7L);
        when(jwt.accessTokenValiditySeconds()).thenReturn(900L);
        assertThat(authSvc.register(new RegisterRequest("newdoc@e.com", "Strong#123", "Doc", "9876543210", Role.DOCTOR,
                "Cardio", null, null, "REG-9")).accessToken()).isEqualTo("acc");

        PasswordResetTokenRepository prRepo = mock(PasswordResetTokenRepository.class);
        AuthEmailService aes = mock(AuthEmailService.class);
        PasswordResetService prs = new PasswordResetService(userRepo, prRepo, rtRepo, pe, aes);
        ReflectionTestUtils.setField(prs, "validityMinutes", 60);
        deactivated.setEnabled(false);
        deactivated.setDeleted(false);
        prs.requestReset("d@e.com");
        deactivated.setEnabled(true);
        deactivated.setDeleted(true);
        prs.requestReset("d@e.com");

        AuthEmailService realAes = new AuthEmailService();
        JavaMailSender jmsAes = mock(JavaMailSender.class);
        when(jmsAes.createMimeMessage()).thenReturn(new JavaMailSenderImpl().createMimeMessage());
        ReflectionTestUtils.setField(realAes, "mailSender", jmsAes);
        ReflectionTestUtils.setField(realAes, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(realAes, "mailFrom", "bad email addr");
        ReflectionTestUtils.setField(realAes, "productName", null);
        ReflectionTestUtils.setField(realAes, "appBaseUrl", "https://app.test");
        realAes.sendPasswordResetEmail(User.builder().id(patId).email("p@e.com").fullName("A B").build(), "tok", 15);

        // 3. HealthcareApplication Flyway strategy
        Flyway fwMock = mock(Flyway.class);
        new HealthcareApplication().flywayMigrationStrategy().migrate(fwMock);
        verify(fwMock).repair();
        verify(fwMock).migrate();
    }
}


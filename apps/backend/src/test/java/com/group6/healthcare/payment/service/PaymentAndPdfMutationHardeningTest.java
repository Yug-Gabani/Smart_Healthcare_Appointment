package com.group6.healthcare.payment.service;

import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CancelAndRefundResponse;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.CreatePaymentOrderResponse;
import com.group6.healthcare.payment.dto.RefundPreviewResponse;
import com.group6.healthcare.payment.dto.RefundTier;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.dto.VerifyPaymentResponse;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.lowagie.text.pdf.PdfReader;
import com.lowagie.text.pdf.parser.PdfTextExtractor;
import com.razorpay.Order;
import com.razorpay.OrderClient;
import com.razorpay.PaymentClient;
import com.razorpay.RazorpayClient;
import com.razorpay.Refund;
import org.json.JSONObject;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.transaction.support.TransactionSynchronization;
import org.springframework.transaction.support.TransactionSynchronizationManager;

import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class PaymentAndPdfMutationHardeningTest {

    @Test
    void pdfReceiptGeneratorKillsVisualLayoutBoundaryAndFallbackMutants() throws Exception {
        PdfReceiptGeneratorService svc = new PdfReceiptGeneratorService();
        Instant fixed = Instant.parse("2026-12-02T10:30:00Z");

        PaymentSuccessEvent populated = new PaymentSuccessEvent(
                UUID.fromString("11111111-1111-1111-1111-111111111111"),
                "patient.test@pulsecare.com",
                "  Rahul Sharma  ",
                "Dr. Ananya Roy (Cardiology)",
                50000L,
                "INR",
                "pay_test123456789",
                "order_test987654321",
                fixed,
                "+919876543210",
                "Tomorrow 10:30 AM"
        );

        byte[] pdf1 = svc.generateReceiptPdf(populated);
        byte[] pdf2 = svc.generateReceiptPdf(populated);

        try (PdfReader r1 = new PdfReader(pdf1); PdfReader r2 = new PdfReader(pdf2)) {
            byte[] page1 = r1.getPageContent(1);
            byte[] page2 = r2.getPageContent(1);
            assertThat(page1).isEqualTo(page2);
            assertThat(page1.length).isGreaterThan(9000);

            String stream = new String(page1, StandardCharsets.ISO_8859_1);
            // Colors and borders set on cells/stripe/cards/ledger emit PDF RGB operators
            assertThat(stream)
                    .contains("0.07843 0.72157 0.65098 rg")
                    .contains("0.04314 0.24706 0.22745 rg")
                    .contains("0.04314 0.24706 0.22745 RG")
                    .contains("0.94118 0.99216 0.98039 rg")
                    .contains("0.97255 0.98039 0.98824 rg")
                    .contains("0.86275 0.98824 0.90588 rg")
                    .contains("0.52549 0.93725 0.67451 RG")
                    .contains("0.83529 0.89804 0.88235 RG")
                    .contains("0.05882 0.46275 0.43137 RG")
                    .contains("2.2 w")
                    .contains("1.5 w")
                    .contains("re");
        }

        // Blank strings exercise textOrDefault trim + blank fallback branch & non-"order_" prefix
        PaymentSuccessEvent blankFields = new PaymentSuccessEvent(
                null, "   ", "   ", "   ", 1000L, "   ", null, "custom_ref_42", fixed, "  ", "   "
        );
        byte[] blankPdf = svc.generateReceiptPdf(blankFields);
        try (PdfReader r = new PdfReader(blankPdf)) {
            String txt = new PdfTextExtractor(r).getTextFromPage(1);
            assertThat(txt)
                    .contains("INV-custom_ref_42")
                    .contains("Rs. 10.00")
                    .contains("Patient")
                    .contains("PulseCare Medical Specialist")
                    .contains("Today 02:00 PM")
                    .contains("N/A");
        }

        assertThatThrownBy(() -> svc.generateReceiptPdf(null))
                .isInstanceOf(NullPointerException.class);
    }

    @Test
    void paymentServiceCreateVerifyPublishReceiptAndDynamicCredentials(@TempDir Path tmp) throws Exception {
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PdfReceiptGeneratorService pdfSvc = new PdfReceiptGeneratorService();
        PaymentReceiptEmailService mailSvc = mock(PaymentReceiptEmailService.class);

        PaymentService svc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, mailSvc);
        when(poRepo.save(any(PaymentOrder.class))).thenAnswer(inv -> {
            PaymentOrder po = inv.getArgument(0);
            if (po.getId() == null) po.setId(UUID.randomUUID());
            return po;
        });

        // 1. Null client -> "order_..." (not order_sim_) & short receipt
        svc.setCredentials("rzp_test_key", "test_secret_abc");
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        User uBlank = User.builder().id(patId).fullName("  ").email("").phone(" ").build();
        Doctor doc = Doctor.builder().id(docId).fullName("Neha Kapoor").specialty("Dermatology").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(uBlank));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));

        CreatePaymentOrderResponse noClientOrd = svc.createOrder(
                new CreatePaymentOrderRequest(45000L, "Custom Name", null, "+911234", docId, null), patId);
        assertThat(noClientOrd.razorpayOrderId()).startsWith("order_").doesNotStartWith("order_sim_");
        assertThat(noClientOrd.receipt()).startsWith("rcpt_");
        assertThat(noClientOrd.receipt().length()).isLessThanOrEqualTo(13);

        // Null doctorId & null patientId + null authUserId
        CreatePaymentOrderResponse anonOrd = svc.createOrder(
                new CreatePaymentOrderRequest(30000L, null, "x@y.com", null, null, null), null);
        assertThat(anonOrd.amountPaise()).isEqualTo(30000L);
        assertThat(anonOrd.currency()).isEqualTo("INR");
        assertThat(svc.resolveSnapshot(PaymentOrder.builder().razorpayOrderId(anonOrd.razorpayOrderId()).build())
                .doctorName()).isEqualTo("PulseCare Specialist Consultant");

        // 2. Mock RazorpayClient orders.create success & failure -> order_sim_
        RazorpayClient rzpClient = mock(RazorpayClient.class);
        OrderClient orderClient = mock(OrderClient.class);
        rzpClient.orders = orderClient;
        Order rzpOrder = new Order(new JSONObject().put("id", "order_live_created_1"));
        when(orderClient.create(any(JSONObject.class))).thenReturn(rzpOrder);
        ReflectionTestUtils.setField(svc, "razorpayClient", rzpClient);

        CreatePaymentOrderResponse liveOrd = svc.createOrder(
                new CreatePaymentOrderRequest(75000L, "Riya", "riya@test.com", "+919000", docId, patId, UUID.randomUUID(), "04:00 PM"), patId);
        assertThat(liveOrd.razorpayOrderId()).isEqualTo("order_live_created_1");
        verify(orderClient).create(any(JSONObject.class));

        when(orderClient.create(any(JSONObject.class))).thenThrow(new RuntimeException("rzp down"));
        CreatePaymentOrderResponse simOrd = svc.createOrder(
                new CreatePaymentOrderRequest(75000L, null, null, null, docId, null), null);
        assertThat(simOrd.razorpayOrderId()).startsWith("order_sim_");
        assertThat(simOrd.razorpayOrderId()).hasSize("order_sim_".length() + 14);

        // 3. resolveSnapshot branches: null po, cache miss with populated user/doc, missing ids
        assertThat(svc.resolveSnapshot(null).doctorName()).isEqualTo("Dr. Specialist Consultant");
        User uFull = User.builder().id(patId).fullName("Priya").email("priya@test.com").phone("+918888").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(uFull));
        PaymentOrder uncachedPo = PaymentOrder.builder()
                .razorpayOrderId("order_uncached_1").patientId(patId).doctorId(docId).build();
        PaymentService.OrderSnapshot resolved = svc.resolveSnapshot(uncachedPo);
        assertThat(resolved.patientName()).isEqualTo("Priya");
        assertThat(resolved.patientEmail()).isEqualTo("priya@test.com");
        assertThat(resolved.patientPhone()).isEqualTo("+918888");
        assertThat(resolved.doctorName()).isEqualTo("Dr. Neha Kapoor (Dermatology)");
        assertThat(resolved.slotTime()).isEqualTo("Consultation Slot");
        // Second call hits cache without extra repo lookup
        assertThat(svc.resolveSnapshot(uncachedPo)).isSameAs(resolved);
        verify(userRepo, times(3)).findById(patId);

        // 4. verifyPayment branches
        assertThatThrownBy(() -> svc.verifyPayment(null))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("  ", "p", "s")))
                .isInstanceOf(IllegalArgumentException.class);

        when(poRepo.findByRazorpayOrderIdForUpdate("order_missing_live")).thenReturn(Optional.empty());
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_missing_live", "pay_1", "sig")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("PaymentOrder not found");

        // Auto-created order_free_ & order_test_
        OutboxEventService outboxEventSvc = mock(OutboxEventService.class);
        OutboxPublisherService outboxPubSvc = mock(OutboxPublisherService.class);
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafka = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(svc, "outboxEventService", outboxEventSvc);
        ReflectionTestUtils.setField(svc, "outboxPublisherService", outboxPubSvc);
        ReflectionTestUtils.setField(svc, "kafkaTemplate", kafka);
        ReflectionTestUtils.setField(svc, "kafkaEnabled", true);

        when(poRepo.findByRazorpayOrderIdForUpdate("order_free_1")).thenReturn(Optional.empty());
        VerifyPaymentResponse freeResp = svc.verifyPayment(new VerifyPaymentRequest("order_free_1", "", ""));
        assertThat(freeResp.status()).isEqualTo("PAID");
        assertThat(freeResp.razorpayPaymentId()).startsWith("pay_test_");
        verify(outboxEventSvc).recordPaymentSuccessEvent(any());
        verify(outboxPubSvc).publishPending();

        when(poRepo.findByRazorpayOrderIdForUpdate("order_test_9")).thenReturn(Optional.empty());
        VerifyPaymentResponse testResp = svc.verifyPayment(new VerifyPaymentRequest("order_test_9", "pay_custom_9", "sig9"));
        assertThat(testResp.razorpayPaymentId()).isEqualTo("pay_custom_9");

        // Idempotent already PAID returns immediately without re-publishing
        PaymentOrder paidPo = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_paid_1")
                .razorpayPaymentId("pay_done_1").status(PaymentOrder.Status.PAID).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_paid_1")).thenReturn(Optional.of(paidPo));
        VerifyPaymentResponse idemResp = svc.verifyPayment(new VerifyPaymentRequest("order_paid_1", "pay_done_1", "x"));
        assertThat(idemResp.status()).isEqualTo("PAID");
        assertThat(idemResp.paymentOrderId()).isEqualTo(paidPo.getId());
        verify(outboxEventSvc, times(2)).recordPaymentSuccessEvent(any()); // unchanged count

        // Replay attack detection on live order
        PaymentOrder createdLive = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_live_99").amountPaise(50000L).currency("INR")
                .status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_99")).thenReturn(Optional.of(createdLive));
        when(poRepo.findByRazorpayPaymentId("pay_reused_1"))
                .thenReturn(Optional.of(PaymentOrder.builder().razorpayOrderId("order_other").build()));
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_live_99", "pay_reused_1", "sig")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("Security violation: Payment ID already redeemed for another order");
    }

    @Test
    void paymentServiceSecurityHmacKafkaAndDynamicCredentials(@TempDir Path tmp) throws Exception {
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PdfReceiptGeneratorService pdfSvc = new PdfReceiptGeneratorService();
        PaymentReceiptEmailService mailSvc = mock(PaymentReceiptEmailService.class);

        PaymentService svc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, mailSvc);
        svc.setCredentials("rzp_live_abc", "live_secret_xyz");
        ReflectionTestUtils.setField(svc, "activeProfile", "prod");
        when(poRepo.save(any(PaymentOrder.class))).thenAnswer(inv -> inv.getArgument(0));

        UUID ordUuid = UUID.randomUUID();
        PaymentOrder livePo = PaymentOrder.builder()
                .id(ordUuid).razorpayOrderId("order_live_sec").amountPaise(60000L).currency("INR")
                .status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_sec")).thenReturn(Optional.of(livePo));

        // Replay throws "Security violation"
        when(poRepo.findByRazorpayPaymentId("pay_other_real"))
                .thenReturn(Optional.of(PaymentOrder.builder().razorpayOrderId("order_different").build()));
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_live_sec", "pay_other_real", "sig")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("Security violation");
        assertThat(livePo.getStatus()).isEqualTo(PaymentOrder.Status.FAILED);

        // Missing signature marks FAILED
        livePo.setStatus(PaymentOrder.Status.CREATED);
        when(poRepo.findByRazorpayPaymentId("pay_clean_1")).thenReturn(Optional.empty());
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_live_sec", "pay_clean_1", "  ")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("missing payment ID or signature");
        assertThat(livePo.getStatus()).isEqualTo(PaymentOrder.Status.FAILED);

        // Bypass signature rejected on live mode in prod
        livePo.setStatus(PaymentOrder.Status.CREATED);
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_live_sec", "pay_clean_1", "test_signature")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("invalid signature for live Razorpay order");
        assertThat(livePo.getStatus()).isEqualTo(PaymentOrder.Status.FAILED);

        // Invalid HMAC rejected
        livePo.setStatus(PaymentOrder.Status.CREATED);
        assertThatThrownBy(() -> svc.verifyPayment(new VerifyPaymentRequest("order_live_sec", "pay_clean_1", "bad_hmac")))
                .isInstanceOf(IllegalArgumentException.class)
                .hasMessageContaining("signature mismatch");
        assertThat(livePo.getStatus()).isEqualTo(PaymentOrder.Status.FAILED);

        // Valid HMAC succeeds & exercises Kafka publish + Kafka failure fallback + TxSync
        livePo.setStatus(PaymentOrder.Status.CREATED);
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafka = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(svc, "kafkaTemplate", kafka);
        ReflectionTestUtils.setField(svc, "kafkaEnabled", true);
        String validSig = svc.computeHmacSha256("order_live_sec|pay_clean_1", "live_secret_xyz");
        VerifyPaymentResponse ok = svc.verifyPayment(new VerifyPaymentRequest("order_live_sec", "pay_clean_1", validSig));
        assertThat(ok.status()).isEqualTo("PAID");
        verify(kafka).send(eq(KafkaPaymentConfig.PAYMENT_RECEIPT_TOPIC), eq("order_live_sec"), any(PaymentSuccessEvent.class));
        verify(mailSvc, never()).onPaymentSuccess(any());

        // Kafka throws -> falls back to mailSvc.onPaymentSuccess
        PaymentOrder livePo2 = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_live_kfail").amountPaise(50000L).currency("INR")
                .status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_kfail")).thenReturn(Optional.of(livePo2));
        when(kafka.send(any(), any(), any())).thenThrow(new RuntimeException("kafka down"));
        String sig2 = svc.computeHmacSha256("order_live_kfail|pay_clean_2", "live_secret_xyz");
        svc.verifyPayment(new VerifyPaymentRequest("order_live_kfail", "pay_clean_2", sig2));
        verify(mailSvc, times(1)).onPaymentSuccess(any());

        // Active transaction defers outboxPublisherService.publishPending() to afterCommit
        OutboxPublisherService outboxPub = mock(OutboxPublisherService.class);
        ReflectionTestUtils.setField(svc, "outboxPublisherService", outboxPub);
        TransactionSynchronizationManager.initSynchronization();
        TransactionSynchronizationManager.setActualTransactionActive(true);
        try {
            when(poRepo.findByRazorpayOrderIdForUpdate("order_test_tx")).thenReturn(Optional.empty());
            svc.verifyPayment(new VerifyPaymentRequest("order_test_tx", "pay_tx", "sig"));
            verify(outboxPub, never()).publishPending();
            for (TransactionSynchronization ts : TransactionSynchronizationManager.getSynchronizations()) {
                ts.afterCommit();
            }
            verify(outboxPub, times(1)).publishPending();
        } finally {
            TransactionSynchronizationManager.clear();
        }

        // getReceiptPdf & getAllOrders & getOrderByRazorpayId
        when(poRepo.findByRazorpayOrderId("missing_ord")).thenReturn(Optional.empty());
        assertThatThrownBy(() -> svc.getReceiptPdf("missing_ord"))
                .isInstanceOf(IllegalArgumentException.class);
        PaymentOrder noPayId = PaymentOrder.builder()
                .razorpayOrderId("order_mock_88").amountPaise(40000L).currency("INR")
                .createdAt(Instant.parse("2026-12-01T00:00:00Z")).build();
        when(poRepo.findByRazorpayOrderId("order_mock_88")).thenReturn(Optional.of(noPayId));
        byte[] pdfBytes = svc.getReceiptPdf("order_mock_88");
        try (PdfReader reader = new PdfReader(pdfBytes)) {
            assertThat(new PdfTextExtractor(reader).getTextFromPage(1)).contains("pay_mock__mock_88");
        }
        when(poRepo.findByAppointmentId(ordUuid)).thenReturn(Optional.of(noPayId));
        assertThat(svc.getReceiptPdfByAppointmentId(ordUuid).length).isGreaterThan(1000);
        when(poRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(noPayId));
        assertThat(svc.getAllOrders()).containsExactly(noPayId);
        assertThat(svc.getOrderByRazorpayId("order_mock_88")).contains(noPayId);

        // refreshCredentialsFromFiles & syncToEnvFiles
        Path ymlPath = tmp.resolve("application.yml");
        Path envPath = tmp.resolve(".env");
        Files.writeString(ymlPath, "razorpay:\n  key-id: rzp_test_dyn999\n  key-secret: ${VAR:dyn_sec_999}\n");
        Files.writeString(envPath, "RAZORPAY_KEY_ID=old_id\nRAZORPAY_KEY_SECRET=old_sec\n");

        PaymentService dynSvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, mailSvc);
        ReflectionTestUtils.setField(dynSvc, "testMode", false);
        ReflectionTestUtils.setField(dynSvc, "activeProfile", "prod");
        ReflectionTestUtils.setField(dynSvc, "razorpayKeyId", "rzp_live_real");
        dynSvc.refreshCredentialsFromFiles(new File[]{tmp.resolve("absent.yml").toFile(), ymlPath.toFile()}, new File[]{envPath.toFile()});

        assertThat(dynSvc.getRazorpayKeyId()).isEqualTo("rzp_test_dyn999");
        assertThat(dynSvc.getRazorpayKeySecret()).isEqualTo("dyn_sec_999");
        assertThat(Files.readString(envPath)).contains("RAZORPAY_KEY_ID=rzp_test_dyn999").contains("RAZORPAY_KEY_SECRET=dyn_sec_999");
    }

    @Test
    void refundServiceCoversLiveRazorpayRefundFallbackAndAuditLedger() throws Exception {
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refundRepo = mock(PaymentRefundRepository.class);
        NotificationAuditService auditSvc = mock(NotificationAuditService.class);
        PaymentService paySvc = mock(PaymentService.class);

        RefundService svc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refundRepo, auditSvc, paySvc);

        UUID patId = UUID.randomUUID();
        UUID otherId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        Appointment appt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).createdAt(OffsetDateTime.now()).build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId)
                .slotAt(OffsetDateTime.now().plusHours(48)).booked(true).build();
        PaymentOrder order = PaymentOrder.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).patientId(patId)
                .razorpayPaymentId("pay_real_12345").amountPaise(80000L).status(PaymentOrder.Status.PAID).build();

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).fullName("Rao").specialty("ENT").build()));
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(order));
        when(refundRepo.save(any(PaymentRefund.class))).thenAnswer(inv -> {
            PaymentRefund r = inv.getArgument(0);
            r.setId(UUID.randomUUID());
            return r;
        });

        // Wrong patient & completed/cancelled guards
        assertThatThrownBy(() -> svc.getRefundPreview(apptId, otherId, null))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, otherId, null))
                .isInstanceOf(BusinessRuleException.class);

        RefundPreviewResponse simPreview = svc.getRefundPreview(apptId, patId, 12.0);
        assertThat(simPreview.tier()).isEqualTo(RefundTier.PARTIAL_50);
        assertThat(simPreview.simulatedNotice()).contains("12.0 hours");
        assertThat(simPreview.doctorName()).isEqualTo("Dr. Rao (ENT)");
        assertThat(simPreview.canCancel()).isTrue();
        assertThat(simPreview.paymentStatus()).isEqualTo("PAID");

        // Live Razorpay refund call succeeding with status
        RazorpayClient rzp = mock(RazorpayClient.class);
        PaymentClient paymentsClient = mock(PaymentClient.class);
        rzp.payments = paymentsClient;
        Refund liveRefund = new Refund(new JSONObject().put("id", "rfnd_live_888").put("status", "processed"));
        when(paySvc.getRazorpayClient()).thenReturn(rzp);
        when(paymentsClient.refund(eq("pay_real_12345"), any(JSONObject.class))).thenReturn(liveRefund);

        CancelAndRefundResponse resp = svc.processCancelAndRefund(
                apptId, patId, new CancelAndRefundRequest("Fever gone", 36.0));
        assertThat(resp.refundId()).isEqualTo("rfnd_live_888");
        assertThat(resp.refundStatus()).isEqualTo("PROCESSED");
        assertThat(resp.refundPercentage()).isEqualTo(100);
        assertThat(resp.refundAmountPaise()).isEqualTo(80000L);
        assertThat(order.getStatus()).isEqualTo(PaymentOrder.Status.REFUNDED);
        assertThat(slot.isBooked()).isFalse();
        verify(refundRepo).save(any(PaymentRefund.class));

        // Partial refund with Razorpay exception fallback -> rfnd_test_ & PARTIALLY_REFUNDED
        appt.setStatus(AppointmentStatus.CONFIRMED);
        order.setStatus(PaymentOrder.Status.PAID);
        when(paymentsClient.refund(eq("pay_real_12345"), any(JSONObject.class))).thenThrow(new RuntimeException("timeout"));
        CancelAndRefundResponse partialResp = svc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest(null, 15.0));
        assertThat(partialResp.refundId()).startsWith("rfnd_test_");
        assertThat(partialResp.refundPercentage()).isEqualTo(50);
        assertThat(order.getStatus()).isEqualTo(PaymentOrder.Status.PARTIALLY_REFUNDED);

        // Simulated pay_sim_ & 0% NO_REFUND -> NON_REFUNDABLE
        appt.setStatus(AppointmentStatus.BOOKED);
        order.setRazorpayPaymentId("pay_sim_01");
        order.setStatus(PaymentOrder.Status.PAID);
        CancelAndRefundResponse zeroResp = svc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("Last min", 1.0));
        assertThat(zeroResp.refundStatus()).isEqualTo("NON_REFUNDABLE");
        assertThat(zeroResp.refundAmountPaise()).isEqualTo(0L);

        // Already cancelled throws
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, patId, null))
                .isInstanceOf(BusinessRuleException.class);
        appt.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> svc.processCancelAndRefund(apptId, patId, null))
                .isInstanceOf(BusinessRuleException.class);
        assertThat(svc.getRefundPreview(apptId, patId, null).canCancel()).isFalse();

        PaymentRefund detail = PaymentRefund.builder().id(UUID.randomUUID()).appointmentId(apptId).build();
        when(refundRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(detail));
        assertThat(svc.getRefundDetails(apptId)).contains(detail);
        when(refundRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(otherId)).thenReturn(Optional.empty());
        assertThat(svc.getRefundDetails(otherId)).isEmpty();
    }
}

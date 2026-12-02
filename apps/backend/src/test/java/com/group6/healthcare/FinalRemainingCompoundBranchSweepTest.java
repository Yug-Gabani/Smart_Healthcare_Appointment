package com.group6.healthcare;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.controller.FileController;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.CreatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.CreateReviewRequest;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.PharmacyOrder;
import com.group6.healthcare.clinic.entity.PharmacyOrderStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorReviewRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.QueueAuditEventRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.clinic.service.AdminDashboardService;
import com.group6.healthcare.clinic.service.AdminDoctorService;
import com.group6.healthcare.clinic.service.AdminExportService;
import com.group6.healthcare.clinic.service.AppointmentLifecycleScheduler;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.clinic.service.DoctorReviewService;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.clinic.service.EarlyInvitationService;
import com.group6.healthcare.clinic.service.FileStorageService;
import com.group6.healthcare.clinic.service.PatientHistorySummaryService;
import com.group6.healthcare.clinic.service.PharmacyOrderService;
import com.group6.healthcare.clinic.service.PrescriptionPdfService;
import com.group6.healthcare.clinic.service.PrescriptionService;
import com.group6.healthcare.clinic.service.QueueEmailService;
import com.group6.healthcare.clinic.service.QueueManagerService;
import com.group6.healthcare.clinic.service.RedisSlotReservationService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.config.JwtProperties;
import com.group6.healthcare.config.MailConfig;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.repository.UserNotificationRepository;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.controller.PaymentController;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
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
import com.group6.healthcare.pharmacy.repository.MedicineRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartItemRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCommerceOrderRepository;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.pharmacy.service.PharmacyInvoicePdfService;
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.persistence.EntityManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.core.io.Resource;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.io.ByteArrayInputStream;
import java.io.StringWriter;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class FinalRemainingCompoundBranchSweepTest {

    @TempDir
    Path tempDir;

    @SuppressWarnings("unchecked")
    @Test
    void coversPaymentEmailWhatsAppMinioOutboxRefundAndControllersCompoundBranches() throws Exception {
        // 1. AuthEmailService & QueueEmailService null/null-field variants
        AuthEmailService authEmail = new AuthEmailService();
        ReflectionTestUtils.setField(authEmail, "appBaseUrl", "http://localhost:5173");
        ReflectionTestUtils.setField(authEmail, "mailSender", null);
        ReflectionTestUtils.setField(authEmail, "mailUsername", "user@e.com");
        authEmail.sendPasswordResetEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").build(), "tok", 10);

        JavaMailSender mailSender = mock(JavaMailSender.class);
        jakarta.mail.internet.MimeMessage mime = mock(jakarta.mail.internet.MimeMessage.class);
        when(mailSender.createMimeMessage()).thenReturn(mime);
        ReflectionTestUtils.setField(authEmail, "mailSender", mailSender);
        ReflectionTestUtils.setField(authEmail, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(authEmail, "mailFrom", null);
        ReflectionTestUtils.setField(authEmail, "productName", "PulseCare");
        authEmail.sendPasswordResetEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").fullName("Pat").build(), "tok", 10);
        ReflectionTestUtils.setField(authEmail, "mailUsername", null);
        authEmail.sendPasswordResetEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").fullName("Pat").build(), "tok", 10);

        QueueEmailService qMail = new QueueEmailService();
        ReflectionTestUtils.setField(qMail, "appBaseUrl", "http://localhost:5173");
        qMail.sendQueueAlertEmail(User.builder().email(null).build(), "S", "H", "B", "/p", "Go");
        ReflectionTestUtils.setField(qMail, "mailSender", null);
        ReflectionTestUtils.setField(qMail, "mailUsername", "u@e.com");
        qMail.sendQueueAlertEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").build(), "S", "H", "B", "/p", "Go");
        ReflectionTestUtils.setField(qMail, "mailSender", mailSender);
        ReflectionTestUtils.setField(qMail, "mailUsername", null);
        qMail.sendQueueAlertEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").build(), "S", "H", "B", "/p", "Go");
        ReflectionTestUtils.setField(qMail, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(qMail, "mailFrom", null);
        qMail.sendQueueAlertEmail(User.builder().id(UUID.randomUUID()).email("u@e.com").build(), "S", "H", "B", "/p", "Go");

        // 2. PaymentReceiptEmailService compound branches
        PaymentReceiptEmailService emailSvc = new PaymentReceiptEmailService();
        PdfReceiptGeneratorService pdfMock = mock(PdfReceiptGeneratorService.class);
        when(pdfMock.generateReceiptPdf(any())).thenReturn(null);
        MinioStorageService minioMock = mock(MinioStorageService.class);
        WhatsAppNotificationService waMock = mock(WhatsAppNotificationService.class);
        ReflectionTestUtils.setField(emailSvc, "pdfGeneratorService", pdfMock);
        ReflectionTestUtils.setField(emailSvc, "minioStorageService", minioMock);
        ReflectionTestUtils.setField(emailSvc, "whatsAppService", waMock);
        ReflectionTestUtils.setField(emailSvc, "mailUsername", null);
        ReflectionTestUtils.setField(emailSvc, "mailPassword", null);
        emailSvc.init();
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "u@e.com");
        emailSvc.init();
        ReflectionTestUtils.setField(emailSvc, "mailPassword", "pw");
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        emailSvc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "pay_n1", "order_test_n1", Instant.now(), "+91", ""));
        ReflectionTestUtils.setField(emailSvc, "mailSender", null);
        emailSvc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "pay_n2", "order_test_n2", Instant.now(), "+91", "10 AM"));
        ReflectionTestUtils.setField(emailSvc, "mailUsername", null);
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        emailSvc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "pay_n3", "order_test_n3", Instant.now(), "+91", "10 AM"));

        // 3. WhatsAppNotificationService compound branches + Minio 199/201/300 HTTP status
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        HttpClient http = mock(HttpClient.class);
        ReflectionTestUtils.setField(wa, "httpClient", http);
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        PaymentSuccessEvent ev = new PaymentSuccessEvent(UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "p", "o", Instant.now(), "+91", "10 AM");
        ReflectionTestUtils.setField(wa, "provider", "meta");
        ReflectionTestUtils.setField(wa, "metaAccessToken", null);
        ReflectionTestUtils.setField(wa, "twilioAccountSid", null);
        assertFalse(wa.sendPaymentReceipt(ev));
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "AC");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", null);
        assertFalse(wa.sendPaymentReceipt(ev));
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "TOK");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", null);
        assertFalse(wa.sendPaymentReceipt(ev));
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+14");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "  ");
        assertFalse(wa.sendPaymentReceipt(ev));
        ReflectionTestUtils.setField(wa, "provider", "twilio");
        assertFalse(wa.sendPaymentReceipt(ev));

        HttpResponse<String> r199 = mock(HttpResponse.class);
        when(r199.statusCode()).thenReturn(199);
        when(r199.body()).thenReturn("x");
        HttpResponse<String> r300 = mock(HttpResponse.class);
        when(r300.statusCode()).thenReturn(300);
        when(r300.body()).thenReturn("131047");
        ReflectionTestUtils.setField(wa, "provider", "auto");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "123");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r199);
        assertFalse(wa.sendPaymentReceipt(ev));
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r300).thenReturn(r199);
        assertFalse(wa.sendPaymentReceipt(ev));
        ReflectionTestUtils.setField(wa, "provider", "twilio");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "HX1");
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r199).thenReturn(r300).thenReturn(r199);
        assertFalse(wa.sendPaymentReceipt(ev));
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r300).thenReturn(r199);
        assertFalse(wa.sendPaymentReceipt(ev));

        MinioStorageService minio = new MinioStorageService();
        ReflectionTestUtils.setField(minio, "enabled", true);
        ReflectionTestUtils.setField(minio, "httpClient", http);
        HttpResponse<String> r201 = mock(HttpResponse.class);
        when(r201.statusCode()).thenReturn(201);
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r199);
        assertTrue(minio.uploadReceiptPdf("o", new byte[]{1}).startsWith("/api/"));
        when(http.send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class))).thenReturn(r201);
        assertTrue(minio.uploadReceiptPdf("o", new byte[]{1}).startsWith("http"));

        // 4. PdfReceiptGeneratorService blank slotTime + PaymentService null patientPhone / orderId / null repos + Outbox failedFuture
        PdfReceiptGeneratorService pdfReal = new PdfReceiptGeneratorService();
        assertTrue(pdfReal.generateReceiptPdf(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "p", "o", Instant.now(), "+91", "   ")).length > 50);

        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfReal, null);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "test");
        UUID uid = UUID.randomUUID();
        when(userRepo.findById(uid)).thenReturn(Optional.of(User.builder().id(uid).fullName("P").email("p@e.com").phone(null).build()));
        when(poRepo.save(any())).thenAnswer(inv -> { PaymentOrder o = inv.getArgument(0); o.setId(UUID.randomUUID()); return o; });
        assertNotNull(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, null, null, "", null, null), uid));
        assertThrows(IllegalArgumentException.class, () -> paySvc.verifyPayment(new VerifyPaymentRequest(null, "p", "s")));

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        UUID aId = UUID.randomUUID();
        when(poRepo.findByAppointmentId(aId)).thenReturn(Optional.empty());
        Appointment fullIds = Appointment.builder().id(aId).doctorId(UUID.randomUUID()).patientId(uid).slotId(UUID.randomUUID()).build();
        when(apptRepo.findById(aId)).thenReturn(Optional.of(fullIds));
        when(userRepo.findById(uid)).thenReturn(Optional.of(User.builder().id(uid).fullName("P").email("p@e.com").phone(null).build()));
        ReflectionTestUtils.setField(paySvc, "appointmentRepository", apptRepo);
        ReflectionTestUtils.setField(paySvc, "doctorRepository", null);
        ReflectionTestUtils.setField(paySvc, "userRepository", userRepo);
        assertNotNull(paySvc.getReceiptPdfByAppointmentId(aId));
        ReflectionTestUtils.setField(paySvc, "userRepository", null);
        assertNotNull(paySvc.getReceiptPdfByAppointmentId(aId));

        PaymentOutboxRepository outboxRepo = mock(PaymentOutboxRepository.class);
        NotificationAuditService auditSvc = mock(NotificationAuditService.class);
        KafkaTemplate<String, PaymentSuccessEvent> kafkaTmpl = mock(KafkaTemplate.class);
        OutboxPublisherService outboxSvc = new OutboxPublisherService(outboxRepo, new ObjectMapper(), auditSvc);
        ReflectionTestUtils.setField(outboxSvc, "kafkaTemplate", kafkaTmpl);
        String json = new ObjectMapper().registerModule(new com.fasterxml.jackson.datatype.jsr310.JavaTimeModule()).writeValueAsString(ev);
        PaymentOutbox ob = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("o_f").eventType("E").payload(json).status(PaymentOutbox.Status.PENDING).retryCount(0).build();
        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(ob));
        when(kafkaTmpl.send(any(), any(), any())).thenReturn(CompletableFuture.failedFuture(new RuntimeException("kafka err")));
        outboxSvc.publishPending();

        // 5. RefundService userId==null, CANCELLED status, order==null, paymentId==null + PaymentController null principal + Testbench null fields
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        PaymentService mockPay = mock(PaymentService.class);
        RefundService refSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refRepo, auditSvc, mockPay);
        Appointment canc = Appointment.builder().id(aId).patientId(uid).doctorId(UUID.randomUUID()).slotId(UUID.randomUUID()).status(AppointmentStatus.CANCELLED).build();
        when(apptRepo.findById(aId)).thenReturn(Optional.of(canc));
        assertFalse(refSvc.getRefundPreview(aId, null, null).canCancel());
        Appointment bookNoOrd = Appointment.builder().id(aId).patientId(uid).doctorId(UUID.randomUUID()).slotId(UUID.randomUUID()).status(AppointmentStatus.BOOKED).build();
        when(apptRepo.findById(aId)).thenReturn(Optional.of(bookNoOrd));
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(aId)).thenReturn(Optional.empty());
        assertNotNull(refSvc.processCancelAndRefund(aId, null, null));

        bookNoOrd.setStatus(AppointmentStatus.BOOKED);
        PaymentOrder nullPayIdOrd = PaymentOrder.builder().id(UUID.randomUUID()).patientId(uid).doctorId(UUID.randomUUID()).appointmentId(aId).amountPaise(50000L).razorpayPaymentId(null).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(aId)).thenReturn(Optional.of(nullPayIdOrd));
        when(slotRepo.findById(any())).thenReturn(Optional.of(DoctorSlot.builder().id(UUID.randomUUID()).slotAt(OffsetDateTime.now().plusHours(48)).build()));
        assertNotNull(refSvc.processCancelAndRefund(aId, uid, null));

        PaymentController payCtrl = new PaymentController(mockPay, auditSvc, refSvc);
        when(apptRepo.findById(aId)).thenReturn(Optional.of(canc));
        assertNotNull(payCtrl.getRefundPreview(null, aId, null));
        when(apptRepo.findById(aId)).thenReturn(Optional.of(bookNoOrd));
        bookNoOrd.setStatus(AppointmentStatus.BOOKED);
        assertNotNull(payCtrl.cancelAndRefund(null, aId, null));

        PaymentTestbenchController tb = new PaymentTestbenchController(mockPay, poRepo, userRepo, docRepo, apptRepo, mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp");
        ReflectionTestUtils.setField(tb, "mailUsername", "u");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "1");
        ReflectionTestUtils.setField(tb, "twilioFrom", "2");
        when(mockPay.createOrder(any(), any())).thenReturn(new com.group6.healthcare.payment.dto.CreatePaymentOrderResponse(UUID.randomUUID(), "o_tb", 50000L, "INR", "k", "r", "CREATED"));
        when(mockPay.getRazorpayKeySecret()).thenReturn(null);
        when(mockPay.computeHmacSha256(any(), any())).thenReturn("s");
        when(mockPay.verifyPayment(any())).thenReturn(new com.group6.healthcare.payment.dto.VerifyPaymentResponse("PAID", "o_tb", "p", UUID.randomUUID()));
        when(mockPay.getReceiptPdf(any())).thenReturn(new byte[1]);
        assertNotNull(tb.simulatePayment(new PaymentTestbenchController.SimulatePaymentInput(null, null, null, null, null, null)));
        assertNotNull(tb.checkAllApis());
    }

    @Test
    void coversPharmacyCommerceClinicServicesConfigsControllersCompoundBranches() throws Exception {
        // 1. Config & DTO/Entity remaining edges
        PrescriptionItem item = new PrescriptionItem();
        item.setMealTimingCsv(null);
        assertEquals(1, item.getMealTimingList().size());

        String secret32 = "01234567890123456789012345678901";
        assertEquals("smart-healthcare", new JwtProperties(secret32, 10, 5, null).issuer());
        MailConfig mc = new MailConfig();
        ReflectionTestUtils.setField(mc, "host", "localhost");
        ReflectionTestUtils.setField(mc, "port", 25);
        ReflectionTestUtils.setField(mc, "username", null);
        ReflectionTestUtils.setField(mc, "password", null);
        assertNotNull(mc.javaMailSender());

        // 2. PharmacyCommerceOrderService compound branches
        PharmacyCommerceOrderRepository poRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCartItemRepository ciRepo = mock(PharmacyCartItemRepository.class);
        MedicineRepository medRepo = mock(MedicineRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PharmacyCommerceOrderService pharmSvc = new PharmacyCommerceOrderService(
                poRepo, cartRepo, ciRepo, medRepo, userRepo, rxRepo, new PharmacyInvoicePdfService());
        UUID uid = UUID.randomUUID();
        when(userRepo.findById(uid)).thenReturn(Optional.of(User.builder().id(uid).fullName("P").build()));
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(PharmacyCart.builder().id(UUID.randomUUID()).userId(uid).items(null).build()));
        assertThrows(IllegalArgumentException.class,
                () -> pharmSvc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "9", "S", "C", "ST", "1", null, "")));

        Medicine overDiscounted = Medicine.builder().id(UUID.randomUUID()).name("M").pricePaise(100L).discountedPricePaise(200L).stockQuantity(5).active(true).build();
        Medicine zeroMed = Medicine.builder().id(UUID.randomUUID()).name("Free").pricePaise(0L).discountedPricePaise(null).stockQuantity(5).active(true).build();
        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(PharmacyCart.builder().id(UUID.randomUUID()).userId(uid)
                .items(List.of(PharmacyCartItem.builder().medicine(overDiscounted).quantity(1).build())).build()));
        when(poRepo.save(any())).thenAnswer(inv -> { PharmacyCommerceOrder o = inv.getArgument(0); o.setId(UUID.randomUUID()); return o; });
        assertEquals(5200L, pharmSvc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "9", "S", "C", "ST", "1", null, "")).amountPaise());

        when(cartRepo.findByUserId(uid)).thenReturn(Optional.of(PharmacyCart.builder().id(UUID.randomUUID()).userId(uid)
                .items(new java.util.ArrayList<>(List.of(PharmacyCartItem.builder().medicine(zeroMed).quantity(1).build()))).build()));
        assertEquals(0L, pharmSvc.createCheckoutOrder(uid, new PharmacyCheckoutRequest("N", "9", "S", "C", "ST", "1", null, "")).amountPaise());

        PharmacyCommerceOrder realOrd = PharmacyCommerceOrder.builder().id(UUID.randomUUID()).userId(uid)
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT).paymentStatus(CommercePaymentStatus.PENDING)
                .razorpayOrderId("order_real_cov").items(List.of()).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_real_cov")).thenReturn(Optional.of(realOrd));
        ReflectionTestUtils.setField(pharmSvc, "razorpayKeySecret", "sec");
        ReflectionTestUtils.setField(pharmSvc, "razorpayKeyId", "rzp_live_mock");
        ReflectionTestUtils.setField(pharmSvc, "activeProfile", null);
        assertEquals("SUCCESS", pharmSvc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_cov", "p", "test_signature")).paymentStatus());

        realOrd.setPaymentStatus(CommercePaymentStatus.PENDING);
        ReflectionTestUtils.setField(pharmSvc, "razorpayKeyId", "rzp_live_real");
        assertThrows(IllegalArgumentException.class,
                () -> pharmSvc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_cov", "p", "test_signature")));

        ReflectionTestUtils.setField(pharmSvc, "razorpayKeyId", "rzp_live_placeholder");
        assertEquals("SUCCESS", pharmSvc.verifyPayment(uid, new VerifyPharmacyPaymentRequest("order_real_cov", "p", "test_signature")).paymentStatus());

        // 3. ConsultationService + PatientHistorySummaryService + AppointmentService compound branches
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        ConsultationService consSvc = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);

        UUID apptId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        Appointment bookedNoSlot = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(null)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.BOOKED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(bookedNoSlot));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName("Who").build()));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(ConsultationSession.builder().appointmentId(apptId).status(ConsultationSessionStatus.SCHEDULED).build()));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertNotNull(consSvc.getDialogueHistory(apptId, docUserId));

        Appointment confAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(confAppt));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).build()));
        // doc == null branch on L387 during startConsultation
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName("Who").build()))
                .thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName("Who").build()))
                .thenReturn(Optional.empty())
                .thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName("Who").build()));
        ReflectionTestUtils.setField(consSvc, "notificationService", mock(UserNotificationService.class));
        assertNotNull(consSvc.startConsultation(apptId, docUserId));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName("Who").build()));

        assertThrows(BusinessRuleException.class, () -> consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", null, null, "x", 0L)));
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        when(redis.execute(any(), anyList(), any(), any())).thenReturn(999L);
        when(redis.opsForZSet()).thenReturn(null);
        ReflectionTestUtils.setField(consSvc, "redisTemplate", redis);
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, null, "{\"text\":\"ok\"}", 0L));
        assertTrue(consSvc.pollSignals(apptId, docUserId, Long.MAX_VALUE - 1).isEmpty());
        assertFalse(consSvc.pollSignals(apptId, docUserId, 0L).isEmpty());
        ReflectionTestUtils.setField(consSvc, "redisTemplate", null);

        String detBlank = ReflectionTestUtils.invokeMethod(consSvc, "buildDeterministicCommunicationSummary",
                "P", "D", "C", "", null, "", null, "No speaker line\n   \nhello");
        assertTrue(detBlank.contains("Takeaways"));
        consSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", "{\"text\":\"good\"}", 0L));
        assertNotNull(consSvc.endConsultation(apptId, docUserId, new ConsultationEndRequest(null, "N", "O", "A", "F")));

        // PatientHistorySummaryService null branches
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        PrescriptionRepository pRxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository pItemRepo = mock(PrescriptionItemRepository.class);
        PatientHistorySummaryService histSvc = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, triageRepo, sessRepo, pRxRepo, pItemRepo, new ObjectMapper());
        ReflectionTestUtils.setField(histSvc, "aiServiceUrl", null);
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(confAppt));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Alex").gender("  ").allergies(" ").conditions(null).build()));
        when(sessRepo.findByAppointmentIdIn(any())).thenReturn(List.of(ConsultationSession.builder().appointmentId(apptId).summaryDoctorAdvice(null).build()));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                TriageAssessment.builder().id(UUID.randomUUID()).patientId(patId).chiefComplaint(null).symptomsJson(null).urgency(Urgency.ROUTINE).build()));
        assertFalse(histSvc.getPreVisitSummary(docUserId, apptId).aiPowered());

        RestClient.Builder hb = RestClient.builder();
        MockRestServiceServer hServer = MockRestServiceServer.bindTo(hb).build();
        ReflectionTestUtils.setField(histSvc, "restClient", hb.build());
        ReflectionTestUtils.setField(histSvc, "aiServiceUrl", "http://ai.local");
        hServer.expect(requestTo("http://ai.local/summarize-patient-history")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("null", MediaType.APPLICATION_JSON));
        assertFalse(histSvc.getPreVisitSummary(docUserId, apptId).aiPowered());
        hServer.reset();
        hServer.expect(requestTo("http://ai.local/summarize-patient-history")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"plain_language_summary\":null}", MediaType.APPLICATION_JSON));
        assertFalse(histSvc.getPreVisitSummary(docUserId, apptId).aiPowered());
        hServer.reset();
        hServer.expect(requestTo("http://ai.local/summarize-patient-history")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"plain_language_summary\":\"Ok\",\"disclaimer\":null}", MediaType.APPLICATION_JSON));
        assertFalse(histSvc.getPreVisitSummary(docUserId, apptId).aiPowered());

        // AppointmentService missing small branches
        FileStorageService mockFs = mock(FileStorageService.class);
        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, mockFs);
        ReflectionTestUtils.setField(apptSvc, "notificationService", mock(UserNotificationService.class));
        Doctor docNoUid = Doctor.builder().id(docId).userId(null).fullName(null).build();
        Appointment aOk = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.CONFIRMED).urgency(Urgency.ROUTINE).build();
        DoctorSlot bookSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(1)).build();
        DoctorSlot pastOld = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(null).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(docNoUid));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(bookSlot)).thenReturn(Optional.of(pastOld));
        when(apptRepo.save(any())).thenAnswer(inv -> { Appointment a = inv.getArgument(0); if (a.getId() == null) a.setId(UUID.randomUUID()); return a; });
        assertNotNull(apptSvc.book(patId, new com.group6.healthcare.clinic.dto.BookAppointmentRequest(docId, slotId, null, ConsultationType.IN_PERSON, null, null)));

        DoctorSlot otherSlot = DoctorSlot.builder().id(UUID.randomUUID()).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(2)).build();
        when(slotRepo.findForUpdate(otherSlot.getId())).thenReturn(Optional.of(otherSlot));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(aOk));
        assertNotNull(apptSvc.reschedule(patId, apptId, otherSlot.getId()));

        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(docNoUid));
        ConsultationSessionRepository csRepo = mock(ConsultationSessionRepository.class);
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", csRepo);
        aOk.setStatus(AppointmentStatus.BOOKED);
        aOk.setConsultationType(ConsultationType.VIDEO);
        when(csRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(ConsultationSession.builder()
                .status(ConsultationSessionStatus.COMPLETED).endedAt(OffsetDateTime.now())
                .summaryChiefComplaint("C").summaryDoctorAdvice("Existing").build()));
        assertNotNull(apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, "R", null)));
        assertNotNull(apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null)));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(aOk));
        aOk.setStatus(AppointmentStatus.BOOKED);
        aOk.setOriginalWindowEnd(OffsetDateTime.now().plusHours(1));
        when(slotRepo.findById(otherSlot.getId())).thenReturn(Optional.of(DoctorSlot.builder().id(otherSlot.getId()).slotAt(null).build()));
        assertNotNull(apptSvc.get(apptId, patId));
        when(slotRepo.findById(otherSlot.getId())).thenReturn(Optional.of(otherSlot));
        assertNotNull(apptSvc.get(apptId, patId));
        ReflectionTestUtils.setField(apptSvc, "appointmentWindowRepository", null);
        ReflectionTestUtils.invokeMethod(apptSvc, "releaseWindowSeat", aOk);

        // 4. Remaining clinic, pdf, scheduler, file storage, review, controller small branches
        PaymentOrderRepository dashPoRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository dashRefRepo = mock(PaymentRefundRepository.class);
        AdminDashboardService dash = new AdminDashboardService(
                docRepo, userRepo, apptRepo, slotRepo, mock(HospitalRepository.class), dashPoRepo, dashRefRepo, mock(PaymentOutboxRepository.class));
        when(dashRefRepo.findAll()).thenReturn(List.of(PaymentRefund.builder().createdAt(Instant.now()).refundAmountPaise(null).build()));
        assertNotNull(dash.getAnalytics(3));

        AdminExportService export = new AdminExportService(apptRepo, dashPoRepo, userRepo, docRepo, slotRepo, mock(EntityManager.class));
        Appointment expA = Appointment.builder().id(UUID.randomUUID()).doctorId(docId).patientId(patId).build();
        when(apptRepo.findByCreatedAtBetween(any(), any(), any())).thenReturn(new PageImpl<>(List.of(expA), PageRequest.of(0, 200), 1));
        when(docRepo.findAllById(any())).thenReturn(List.of(Doctor.builder().id(docId).fullName("D").specialty(null).hospital(null).consultationFee(null).build()));
        export.streamAppointmentsCsv(null, null, null, new StringWriter());

        PrescriptionPdfService rxPdf = new PrescriptionPdfService();
        assertTrue(rxPdf.render(new PrescriptionResponse(
                UUID.randomUUID(), null, patId, "P", docId, "D", "S", "H", null,
                PrescriptionStatus.SIGNED, OffsetDateTime.now(), null, null, null, 3, null,
                null,
                OffsetDateTime.now(), OffsetDateTime.now())).length > 50);

        PrescriptionService rxSvc = new PrescriptionService(pRxRepo, pItemRepo, apptRepo, docRepo, userRepo);
        ReflectionTestUtils.invokeMethod(rxSvc, "replaceItems", UUID.randomUUID(), List.of(
                new PrescriptionItemDto(null, "M", "1", "OD", "1d", null, null)));

        DoctorService docSvc = new DoctorService(docRepo, slotRepo, mock(AppointmentWindowRepository.class));
        Doctor dFullSlots = Doctor.builder().id(docId).build();
        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of(dFullSlots));
        when(slotRepo.findOpenSlots(any(), any())).thenReturn(java.util.Collections.nCopies(30, new DoctorSlot()));
        when(slotRepo.findSlotsLimited(any(), any(), any())).thenReturn(java.util.Collections.nCopies(30, DoctorSlot.builder().slotAt(OffsetDateTime.now()).build()));
        when(docRepo.findById(docId)).thenReturn(Optional.of(dFullSlots));
        docSvc.replenishAllApprovedDoctors();
        docSvc.listOpenSlots(docId);

        com.group6.healthcare.clinic.repository.DoctorReviewRepository revRepo = mock(DoctorReviewRepository.class);
        when(revRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        DoctorReviewService revSvc = new DoctorReviewService(revRepo, apptRepo, docRepo, userRepo);
        Appointment compA = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).status(AppointmentStatus.COMPLETED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(compA));
        when(userRepo.findById(patId)).thenReturn(Optional.empty());
        assertEquals("Verified Patient", revSvc.createReview(patId, apptId, new CreateReviewRequest(5, "c", "t", true)).patientName());

        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        when(invRepo.save(any())).thenAnswer(inv -> {
            EarlyConsultationInvitation e = inv.getArgument(0);
            if (e.getId() == null) e.setId(UUID.randomUUID());
            return e;
        });
        EarlyInvitationService invSvc = new EarlyInvitationService(apptRepo, docRepo, invRepo, new BookingProperties());
        Appointment invApp = Appointment.builder().id(apptId).doctorId(docId).patientId(patId).status(AppointmentStatus.CONFIRMED).queueStatus(QueueStatus.WAITING).build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).build()));
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.of(invApp));
        assertThrows(ConflictException.class, () -> invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));
        ReflectionTestUtils.setField(invSvc, "users", userRepo);
        invApp.setQueueStatus(QueueStatus.SCHEDULED);
        assertNotNull(invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));
        when(invRepo.findByStatusAndExpiresAtBefore(any(), any())).thenReturn(List.of(
                EarlyConsultationInvitation.builder().appointmentId(UUID.randomUUID()).status(EarlyInvitationStatus.PENDING).build()));
        when(apptRepo.findById(any())).thenReturn(Optional.empty());
        assertEquals(1, invSvc.expire());

        AppointmentLifecycleScheduler sched = new AppointmentLifecycleScheduler(apptRepo, invSvc);
        when(apptRepo.findQueueStatusBefore(any(), any())).thenReturn(List.of());
        when(apptRepo.findLiveAppointmentsPastCutoff(any())).thenReturn(List.of());
        sched.sweepElapsedAppointments();

        QueueManagerService qMgr = new QueueManagerService(apptRepo, docRepo, mock(QueueAuditEventRepository.class), new BookingProperties());
        invApp.setQueueStatus(QueueStatus.CLAIMED);
        assertNotNull(qMgr.release(docUserId, apptId));

        TriageAttachmentRepository attRepo = mock(TriageAttachmentRepository.class);
        when(attRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        FileStorageService fsSvc = new FileStorageService(tempDir.toString(), "f", attRepo, Optional.empty());
        assertThrows(com.group6.healthcare.common.exception.ResourceNotFoundException.class, () -> fsSvc.loadAsResource("missing.txt"));
        MockMultipartFile nullNameFile = new MockMultipartFile("file", null, "text/plain", "hi".getBytes());
        assertNotNull(fsSvc.storeFile(patId, nullNameFile, null, null, null));
        UUID nullStoredAttId = UUID.randomUUID();
        when(attRepo.findById(nullStoredAttId)).thenReturn(Optional.of(
                TriageAttachment.builder().id(nullStoredAttId).patientId(patId).storedFileName(null).build()));
        fsSvc.deleteAttachment(patId, nullStoredAttId, true);

        PatientProfileController profCtrl = new PatientProfileController(userRepo);
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).email("e").fullName("N").build()));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertNull(profCtrl.update(new AppUserPrincipal(patId, "e", "p", "PATIENT", true),
                new UpdatePatientProfileRequest("N", "", null, null, null, null, null, null, null, null, null, null, null)).data().phone());

        UserNotificationRepository notifRepo = mock(UserNotificationRepository.class);
        when(notifRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        UserNotificationService notifSvc = new UserNotificationService(notifRepo);
        notifSvc.notifyOnce(patId, NotificationType.SYSTEM, "t", "m", "/a", null);
        when(notifRepo.existsByUserIdAndTypeAndReferenceId(patId, NotificationType.SYSTEM, "ref1")).thenReturn(true);
        assertNull(notifSvc.notifyOnce(patId, NotificationType.SYSTEM, "t", "m", "/a", "ref1"));

        PharmacyOrderService clinPoSvc = new PharmacyOrderService(mock(com.group6.healthcare.clinic.repository.PharmacyOrderRepository.class), pRxRepo, pItemRepo, docRepo, userRepo);
        assertNull(ReflectionTestUtils.invokeMethod(clinPoSvc, "blankToNull", (String) null));

        AdminDoctorService admDoc = new AdminDoctorService(docRepo, mock(DoctorScheduleTemplateRepository.class), userRepo, apptRepo);
        when(docRepo.findByStatus(DoctorStatus.PENDING)).thenReturn(List.of(Doctor.builder().id(docId).userId(null).reviewCount(5).status(DoctorStatus.PENDING).build()));
        assertEquals(5, admDoc.listByStatus(DoctorStatus.PENDING).get(0).reviewCount());

        RedisSlotReservationService redisMeta = new RedisSlotReservationService();
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        StringRedisTemplate rt2 = mock(StringRedisTemplate.class);
        when(rt2.opsForValue()).thenReturn(vOps);
        when(vOps.get(anyString())).thenReturn(patId.toString());
        when(rt2.getExpire(anyString())).thenReturn(-1L);
        ReflectionTestUtils.setField(redisMeta, "redisTemplate", rt2);
        assertEquals(0L, redisMeta.getHoldMetadata(slotId, patId).remainingSeconds());

        FileController fCtrl = new FileController(fsSvc, docRepo, apptRepo);
        Path txt = Files.writeString(tempDir.resolve("sample.txt"), "hello");
        assertNotNull(fCtrl.getFile(txt.getFileName().toString()));
    }

    @SuppressWarnings("unchecked")
    @Test
    void coversLastRemainingReachableBranches() throws Exception {
        // 1. PaymentReceiptEmailService blank mailPassword + WhatsApp blank twilioFromNumber + Refund zero/null order
        PaymentReceiptEmailService emailSvc = new PaymentReceiptEmailService();
        JavaMailSender mailSender = mock(JavaMailSender.class);
        PdfReceiptGeneratorService pdfMock = mock(PdfReceiptGeneratorService.class);
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        ReflectionTestUtils.setField(emailSvc, "pdfGeneratorService", pdfMock);
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(emailSvc, "mailPassword", "   ");
        emailSvc.init();
        emailSvc.onPaymentSuccess(new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "P", "D", 50000L, "INR", "pay_p0", "order_test_p0", Instant.now(), "+91", "10 AM"));

        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "AC");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "TOK");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "");
        assertFalse((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+9199", "hi"));
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "");
        assertFalse((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+9199", "hi"));

        // 2. RedisSlotReservationService ttl=0 and heldByMe=false
        RedisSlotReservationService redisMeta = new RedisSlotReservationService();
        StringRedisTemplate rt = mock(StringRedisTemplate.class);
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        when(rt.opsForValue()).thenReturn(vOps);
        UUID s1 = UUID.randomUUID();
        UUID owner = UUID.randomUUID();
        UUID other = UUID.randomUUID();
        when(vOps.get(anyString())).thenReturn(owner.toString());
        when(rt.getExpire(anyString())).thenReturn(0L);
        ReflectionTestUtils.setField(redisMeta, "redisTemplate", rt);
        assertFalse(redisMeta.getHoldMetadata(s1, other).heldByYou());
        RedisSlotReservationService localMeta = new RedisSlotReservationService();
        localMeta.acquireHold(s1, owner, 300L);
        assertFalse(localMeta.getHoldMetadata(s1, other).heldByYou());

        // 3. AdminDashboardService null status on appointment
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        AdminDashboardService dash = new AdminDashboardService(
                docRepo, userRepo, apptRepo, slotRepo, mock(HospitalRepository.class),
                mock(PaymentOrderRepository.class), mock(PaymentRefundRepository.class), mock(PaymentOutboxRepository.class));
        when(apptRepo.findAll()).thenReturn(List.of(Appointment.builder().doctorId(UUID.randomUUID()).status(null).build()));
        assertNotNull(dash.getAnalytics(1));

        // 4. AppointmentService hydrate null slotAt + CONFIRMED/BOOKED + COMPLETE null notes/null repo + OVERRIDE without "Dr. " + ACCEPT with notes
        FileStorageService mockFs = mock(FileStorageService.class);
        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, mock(TriageAssessmentRepository.class), userRepo, mockFs);
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID docUid = UUID.randomUUID();
        UUID aId = UUID.randomUUID();
        UUID slId = UUID.randomUUID();
        Appointment a = Appointment.builder().id(aId).patientId(patId).doctorId(docId).slotId(slId)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE)
                .originalWindowEnd(OffsetDateTime.now().plusHours(1)).build();
        when(apptRepo.findById(aId)).thenReturn(Optional.of(a));
        when(docRepo.findByUserId(docUid)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUid).fullName("Plain Name").build()));
        when(slotRepo.findById(slId)).thenReturn(Optional.of(DoctorSlot.builder().id(slId).slotAt(null).build()));
        when(slotRepo.findAllById(any())).thenReturn(List.of(DoctorSlot.builder().id(slId).slotAt(null).build()));
        assertEquals(1, apptSvc.hydrateList(List.of(a)).size());
        apptSvc.doctorAction(docUid, aId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, "Urgent", null));
        a.setStatus(AppointmentStatus.BOOKED);
        apptSvc.doctorAction(docUid, aId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.ACCEPT, null, null, "Welcome"));
        ConsultationSessionRepository csRepo = mock(ConsultationSessionRepository.class);
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", csRepo);
        when(csRepo.findByAppointmentId(aId)).thenReturn(Optional.of(ConsultationSession.builder().status(ConsultationSessionStatus.SCHEDULED).build()));
        apptSvc.doctorAction(docUid, aId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null));
        a.setStatus(AppointmentStatus.BOOKED);
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", null);
        apptSvc.doctorAction(docUid, aId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null));

        // 5. ConsultationService deterministic summary null observations/actions & condenseDialoguePoints partial speaker/role + non-TRANSCRIPT_CHUNK no text
        ConsultationService consSvc = new ConsultationService(csRepo, apptRepo, docRepo, slotRepo, userRepo);
        String cond = ReflectionTestUtils.invokeMethod(consSvc, "buildDeterministicCommunicationSummary",
                "P", "D", "C", null, "Advice", null, "Plan", "[10:00] SpeakerOnly: hi\n   \n[10:01] Dr (DOCTOR): Follow up");
        assertTrue(cond.contains("Clinician advice"));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUid).fullName("A").build()));
        when(apptRepo.findById(aId)).thenReturn(Optional.of(Appointment.builder().id(aId).patientId(patId).doctorId(docId)
                .slotId(slId).consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build()));
        consSvc.pushSignal(aId, new ConsultationSignalMessage("CHAT", patId, null, "{\"sender\":\"P\"}", 0L));
        String t = ReflectionTestUtils.invokeMethod(consSvc, "buildTranscriptFromDialogue", aId, "P", "D");
        assertEquals("", t);

        // 6. PatientHistorySummaryService gender=MALE + PrescriptionPdfService null instructions + PrescriptionService empty timings + FileStorage directory unreadable
        PatientHistorySummaryService histSvc = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, mock(TriageAssessmentRepository.class), csRepo,
                mock(PrescriptionRepository.class), mock(PrescriptionItemRepository.class), new ObjectMapper());
        ReflectionTestUtils.setField(histSvc, "aiServiceUrl", "");
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Alex").gender("MALE").build()));
        assertTrue(histSvc.getPreVisitSummary(docUid, aId).plainLanguageSummary().contains("male"));

        PrescriptionPdfService rxPdf = new PrescriptionPdfService();
        assertTrue(rxPdf.render(new PrescriptionResponse(
                UUID.randomUUID(), null, patId, "P", docId, "D", "S", "H", "REG",
                PrescriptionStatus.DRAFT, null, null, null, null, null, null,
                List.of(new PrescriptionItemDto(null, "Med", "1", "OD", "1d", null, List.of())),
                OffsetDateTime.now(), OffsetDateTime.now())).length > 50);

        PrescriptionService rxSvc = new PrescriptionService(
                mock(PrescriptionRepository.class), mock(PrescriptionItemRepository.class), apptRepo, docRepo, userRepo);
        ReflectionTestUtils.invokeMethod(rxSvc, "replaceItems", UUID.randomUUID(),
                List.of(new PrescriptionItemDto(null, "M", "1", "OD", "1d", null, List.of())));

        QueueManagerService qMgr = new QueueManagerService(apptRepo, docRepo, mock(QueueAuditEventRepository.class), new BookingProperties());
        Appointment eligEarly = Appointment.builder().id(aId).patientId(patId).doctorId(docId).status(AppointmentStatus.CONFIRMED)
                .eligibleForWaitingRoom(true).checkInOpenAt(OffsetDateTime.now().plusHours(1)).originalWindowStart(OffsetDateTime.now().minusHours(5)).build();
        when(apptRepo.findForUpdate(aId)).thenReturn(Optional.of(eligEarly));
        assertNotNull(qMgr.checkIn(patId, aId));
        ReflectionTestUtils.setField(qMgr, "queueEmailService", mock(QueueEmailService.class));
        assertNotNull(qMgr.claim(docUid, aId));
        when(apptRepo.findByDoctorIdAndQueueStatusInOrderByClinicalPriorityDescCheckedInAtAsc(any(), anyList()))
                .thenReturn(List.of(
                        Appointment.builder().status(AppointmentStatus.BOOKED).build(),
                        Appointment.builder().status(AppointmentStatus.CONFIRMED).build()));
        assertEquals(2, qMgr.active(docUid).size());

        EarlyConsultationInvitationRepository invRepo2 = mock(EarlyConsultationInvitationRepository.class);
        EarlyInvitationService invSvc = new EarlyInvitationService(apptRepo, docRepo, invRepo2, new BookingProperties());
        ReflectionTestUtils.setField(invSvc, "queueEmailService", mock(QueueEmailService.class));
        ReflectionTestUtils.setField(invSvc, "users", null);
        when(apptRepo.findForUpdate(aId)).thenReturn(Optional.of(Appointment.builder().id(aId).doctorId(docId).patientId(patId)
                .status(AppointmentStatus.CONFIRMED).queueStatus(QueueStatus.SCHEDULED).build()));
        when(invRepo2.save(any()))
                .thenAnswer(inv -> { EarlyConsultationInvitation e = inv.getArgument(0); e.setId(UUID.randomUUID()); return e; });
        assertNotNull(invSvc.send(docUid, new EarlyInvitationRequest(aId)));

        FileStorageService fsSvc = new FileStorageService(tempDir.toString(), "f", mock(TriageAttachmentRepository.class), Optional.empty());
        Path subDir = tempDir.resolve("dir_not_regular");
        Files.createDirectories(subDir);
        assertThrows(com.group6.healthcare.common.exception.ResourceNotFoundException.class,
                () -> fsSvc.loadAsResource(subDir.getFileName().toString()));
    }
}

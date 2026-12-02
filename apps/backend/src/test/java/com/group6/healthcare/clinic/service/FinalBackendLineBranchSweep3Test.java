package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PatientHistorySummaryResponse;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.MealTiming;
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
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.entity.NotificationAuditLog;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.MinioStorageService;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.NotificationAuditServiceI;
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
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.internet.MimeMessage;
import jakarta.persistence.EntityManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.SimpleTransactionStatus;
import org.springframework.web.client.RestClient;

import java.io.IOException;
import java.io.StringWriter;
import java.net.http.HttpClient;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withServerError;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class FinalBackendLineBranchSweep3Test {

    @Test
    void paymentWhatsAppEmailAndRefundBranchesCovered() throws Exception {
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PdfReceiptGeneratorService pdfSvc = mock(PdfReceiptGeneratorService.class);
        PaymentReceiptEmailService emailSvc = mock(PaymentReceiptEmailService.class);

        when(pdfSvc.generateReceiptPdf(any())).thenReturn(new byte[] {1, 2, 3});
        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, emailSvc);
        ReflectionTestUtils.setField(paySvc, "appointmentRepository", apptRepo);
        ReflectionTestUtils.setField(paySvc, "slotRepository", slotRepo);
        ReflectionTestUtils.setField(paySvc, "activeProfile", "prod");
        paySvc.setCredentials("rzp_test_key", "secret_abc");
        paySvc.setCredentials(null, "secret_abc");
        assertThat(paySvc.getRazorpayClient()).isNull();

        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue",
                "key-id: ${RAZORPAY_KEY_ID:rzp_fallback}", "key-id")).isEqualTo("rzp_fallback");
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue",
                "key-id: \"rzp_literal\"", "key-id")).isEqualTo("rzp_literal");
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue",
                "other: 123", "key-id")).isNull();
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue",
                "key-id: ${RAZORPAY_KEY_ID:   }", "key-id")).isNull();

        // Synthetic appointment receipt fallback with full appointment + null slot/blank phone
        UUID apptId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        when(poRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .createdAt(OffsetDateTime.now()).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).fullName("S").specialty("Cardio").build()));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").email("p@e.com").phone("").build()));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).slotAt(null).build()));
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).containsExactly(1, 2, 3);

        // With phone populated and null appointment fields
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").email("p@e.com").phone("+91999").build()));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(DoctorSlot.builder().id(slotId).slotAt(OffsetDateTime.now()).build()));
        assertThat(paySvc.getReceiptPdfByAppointmentId(apptId)).containsExactly(1, 2, 3);

        // resolveSnapshot(null) and resolveSnapshot with blank user strings
        assertThat(paySvc.resolveSnapshot(null).patientName()).isEqualTo("PulseCare Patient");
        PaymentOrder blankUserPo = PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .razorpayOrderId("ord_blank_u").amountPaise(500L).currency("INR").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName(" ").email("").phone("").build()));
        assertThat(paySvc.resolveSnapshot(blankUserPo).patientName()).isEqualTo("PulseCare Patient");

        // verifyPayment validation, order_free_, replay check, sandbox signature in prod vs dev
        assertThatThrownBy(() -> paySvc.verifyPayment(null)).isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("  ", "p", "s"))).isInstanceOf(IllegalArgumentException.class);
        when(poRepo.save(any())).thenAnswer(inv -> {
            PaymentOrder o = inv.getArgument(0);
            if (o.getId() == null) o.setId(UUID.randomUUID());
            return o;
        });
        when(poRepo.findByRazorpayOrderIdForUpdate("order_free_1")).thenReturn(Optional.empty());
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_free_1", "", "")).status()).isEqualTo("PAID");

        PaymentOrder liveCreated = PaymentOrder.builder().id(UUID.randomUUID()).razorpayOrderId("order_live_1")
                .amountPaise(50000L).currency("INR").status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_1")).thenReturn(Optional.of(liveCreated));
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_live_1", " ", "sig")))
                .isInstanceOf(IllegalArgumentException.class);
        when(poRepo.findByRazorpayPaymentId("pay_replay")).thenReturn(Optional.of(
                PaymentOrder.builder().razorpayOrderId("order_other").build()));
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_live_1", "pay_replay", "sig")))
                .isInstanceOf(IllegalArgumentException.class);

        ReflectionTestUtils.setField(paySvc, "activeProfile", "prod");
        paySvc.setCredentials("rzp_live_123", "secret_abc");
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_live_1", "pay_real", "sandbox_signature")))
                .isInstanceOf(IllegalArgumentException.class);
        assertThat(paySvc.verifyPayment(new VerifyPaymentRequest("order_live_1", "pay_test_ok", "test_signature")).status())
                .isEqualTo("PAID");

        // publishPaymentSuccess email exception catch
        doThrow(new RuntimeException("mail down")).when(emailSvc).onPaymentSuccess(any());
        ReflectionTestUtils.invokeMethod(paySvc, "publishPaymentSuccess", liveCreated);
        assertThatThrownBy(() -> paySvc.computeHmacSha256(null, "secret")).isInstanceOf(RuntimeException.class);

        // WhatsAppNotificationService via mocked HttpClient covering Meta, Template, Twilio, fallbacks
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        HttpClient httpMock = mock(HttpClient.class);
        ReflectionTestUtils.setField(wa, "httpClient", httpMock);
        ReflectionTestUtils.setField(wa, "whatsappEnabled", false);
        PaymentSuccessEvent evt = new PaymentSuccessEvent(apptId, "u@e.com", "Pat", "Dr. A",
                50000L, "INR", "pay_1", "ord_1", Instant.now(), null, "");
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();

        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        ReflectionTestUtils.setField(wa, "provider", "meta");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "pid");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "sid");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "auth");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+14155550100");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "HXXXXX");

        @SuppressWarnings("unchecked")
        HttpResponse<String> r200 = mock(HttpResponse.class);
        when(r200.statusCode()).thenReturn(200);
        when(r200.body()).thenReturn("ok");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r403 = mock(HttpResponse.class);
        when(r403.statusCode()).thenReturn(403);
        when(r403.body()).thenReturn("blocked socialweb firewall");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r131047 = mock(HttpResponse.class);
        when(r131047.statusCode()).thenReturn(400);
        when(r131047.body()).thenReturn("error 131047 outside 24 hours");
        @SuppressWarnings("unchecked")
        HttpResponse<String> r500 = mock(HttpResponse.class);
        when(r500.statusCode()).thenReturn(500);
        when(r500.body()).thenReturn("server err");

        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r200);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r403, r200);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r131047, r200);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        ReflectionTestUtils.setField(wa, "provider", "twilio");
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r500, r200);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();

        ReflectionTestUtils.setField(wa, "provider", "auto");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "whatsapp:+14155550100");
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenReturn(r500, r200);
        assertThat(wa.sendPaymentReceipt(evt)).isTrue();
        ReflectionTestUtils.setField(wa, "metaAccessToken", "");
        when(httpMock.send(any(), any(HttpResponse.BodyHandler.class))).thenThrow(new IOException("net err"));
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat(wa.normalizePhoneNumber(null)).isEqualTo("+919876543210");
        assertThat(wa.normalizePhoneNumber("9876543210")).isEqualTo("+919876543210");
        assertThat(wa.normalizePhoneNumber("919876543210")).isEqualTo("+919876543210");

        // PaymentReceiptEmailService branches
        PaymentReceiptEmailService pre = new PaymentReceiptEmailService();
        JavaMailSender mailMock = mock(JavaMailSender.class);
        MimeMessage mime = new JavaMailSenderImpl().createMimeMessage();
        when(mailMock.createMimeMessage()).thenReturn(mime);
        ReflectionTestUtils.setField(pre, "mailSender", mailMock);
        ReflectionTestUtils.setField(pre, "pdfGeneratorService", pdfSvc);
        ReflectionTestUtils.setField(pre, "minioStorageService", mock(MinioStorageService.class));
        ReflectionTestUtils.setField(pre, "auditService", mock(NotificationAuditService.class));
        ReflectionTestUtils.setField(pre, "whatsAppService", wa);
        ReflectionTestUtils.setField(pre, "mailUsername", "clinic@e.com");
        ReflectionTestUtils.setField(pre, "mailPassword", "app-pass");
        pre.init();

        pre.onPaymentSuccess(null);
        pre.onPaymentSuccess(new PaymentSuccessEvent(apptId, "u@e.com", "P", "D", 100L, "INR", null, "ord_1", Instant.now(), "", ""));

        StringRedisTemplate rt = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        when(rt.opsForValue()).thenReturn(vOps);
        when(vOps.setIfAbsent(anyString(), anyString(), any())).thenReturn(Boolean.FALSE);
        ReflectionTestUtils.setField(pre, "redisTemplate", rt);
        pre.onPaymentSuccess(evt);

        when(vOps.setIfAbsent(anyString(), anyString(), any())).thenReturn(Boolean.TRUE);
        doThrow(new RuntimeException("smtp fail")).when(mailMock).send(any(MimeMessage.class));
        assertThatThrownBy(() -> pre.onPaymentSuccess(new PaymentSuccessEvent(
                apptId, "u@e.com", "P", "D", 100L, "INR", "pay_live_dlq", "order_real_1", Instant.now(), "+919876543210", "Today")))
                .isInstanceOf(RuntimeException.class);
        pre.onDeadLetterEvent(null);
        pre.onDeadLetterEvent(evt);

        // RefundService preview with doctor present & cancel wrong user
        RefundService refSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo,
                mock(PaymentRefundRepository.class), mock(NotificationAuditServiceI.class), paySvc);
        Appointment doneAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.EXPIRED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(doneAppt));
        assertThat(refSvc.getRefundPreview(apptId, patId, null).doctorName()).contains("Dr. S");
        assertThatThrownBy(() -> refSvc.processCancelAndRefund(apptId, UUID.randomUUID(), null))
                .isInstanceOf(BusinessRuleException.class);
    }

    @Test
    void appointmentConsultationHistoryExportRedisFilesAndPharmacyBranchesCovered(@TempDir Path tempDir) throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slot1Id = UUID.randomUUID();
        UUID slot2Id = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        FileStorageService fsMock = mock(FileStorageService.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        RedisSlotReservationService redisSvc = mock(RedisSlotReservationService.class);
        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);

        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsMock);
        ReflectionTestUtils.setField(apptSvc, "appointmentWindowRepository", winRepo);
        ReflectionTestUtils.setField(apptSvc, "redisSlotReservationService", redisSvc);
        ReflectionTestUtils.setField(apptSvc, "earlyConsultationInvitationRepository", invRepo);
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", sessRepo);

        ReflectionTestUtils.invokeMethod(apptSvc, "releaseWindowSeat", (Appointment) null);
        ReflectionTestUtils.invokeMethod(apptSvc, "releaseWindowSeat", Appointment.builder().id(apptId).build());

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. House").specialty("Diag").build();
        DoctorSlot oldSlot = DoctorSlot.builder().id(slot1Id).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(6)).booked(true).build();
        DoctorSlot newSlot = DoctorSlot.builder().id(slot2Id).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(10)).booked(false).build();
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slot1Id)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO)
                .earlyInvitationStatus(EarlyInvitationStatus.PENDING).notes("existing note").build();

        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findForUpdate(slot1Id)).thenReturn(Optional.of(oldSlot));
        when(slotRepo.findForUpdate(slot2Id)).thenReturn(Optional.of(newSlot));
        when(redisSvc.isSlotAvailableForPatient(slot2Id, patId)).thenReturn(true);
        when(apptRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(invRepo.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING))
                .thenReturn(Optional.of(EarlyConsultationInvitation.builder().id(UUID.randomUUID()).build()));

        // Reschedule guards and success path
        assertThatThrownBy(() -> apptSvc.reschedule(patId, apptId, slot1Id)).isInstanceOf(BusinessRuleException.class);
        when(redisSvc.isSlotAvailableForPatient(slot2Id, patId)).thenReturn(false);
        when(redisSvc.getHoldMetadata(slot2Id, patId)).thenReturn(new RedisSlotReservationService.HoldMetadata(true, false, 60L));
        assertThatThrownBy(() -> apptSvc.reschedule(patId, apptId, slot2Id)).isInstanceOf(ConflictException.class);
        when(redisSvc.isSlotAvailableForPatient(slot2Id, patId)).thenReturn(true);
        assertThat(apptSvc.reschedule(patId, apptId, slot2Id).rescheduleCount()).isEqualTo(1);

        // OVERRIDE_URGENCY & COMPLETE on video session
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, null, "r", null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, "  ", null)))
                .isInstanceOf(BusinessRuleException.class);
        apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, "chest pain", null));
        ConsultationSession videoSess = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .status(ConsultationSessionStatus.WAITING).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(videoSess));
        apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "Take rest"));
        assertThat(videoSess.getSummaryDoctorAdvice()).isEqualTo("Take rest");

        // bookFollowUp + get guard
        assertThatThrownBy(() -> apptSvc.get(apptId, UUID.randomUUID())).isInstanceOf(BusinessRuleException.class);
        DoctorSlot followSlot = DoctorSlot.builder().id(UUID.randomUUID()).doctorId(docId).slotAt(OffsetDateTime.now().plusDays(5)).booked(false).build();
        when(slotRepo.findForUpdate(followSlot.getId())).thenReturn(Optional.of(followSlot));
        when(redisSvc.isSlotAvailableForPatient(followSlot.getId(), patId)).thenReturn(true);
        assertThat(apptSvc.bookFollowUp(patId, apptId, followSlot.getId(), ConsultationType.IN_PERSON).chiefComplaint())
                .isEqualTo("Follow-up visit");

        // ConsultationService: createSessionSafely races, pushSignal validation, buildTranscriptFromDialogue, condenseDialoguePoints
        UUID activeApptId = UUID.randomUUID();
        DoctorSlot activeSlot = DoctorSlot.builder().id(slot1Id).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).booked(true).build();
        Appointment activeAppt = Appointment.builder().id(activeApptId).patientId(patId).doctorId(docId).slotId(slot1Id)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO).build();
        when(apptRepo.findById(activeApptId)).thenReturn(Optional.of(activeAppt));
        when(slotRepo.findById(slot1Id)).thenReturn(Optional.of(activeSlot));
        when(slotRepo.findById(slot2Id)).thenReturn(Optional.of(newSlot));

        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        // COMPLETED appointment with missing session returns read-only completed view
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        assertThat(cs.getOrCreateSession(apptId, docUserId).canJoin()).isFalse();

        PlatformTransactionManager txMgr = mock(PlatformTransactionManager.class);
        when(txMgr.getTransaction(any())).thenReturn(new SimpleTransactionStatus());
        ReflectionTestUtils.setField(cs, "transactionManager", txMgr);
        when(sessRepo.findByAppointmentId(activeApptId)).thenReturn(Optional.empty(), Optional.empty(), Optional.of(videoSess));
        when(sessRepo.saveAndFlush(any())).thenThrow(new DataIntegrityViolationException("dup"));
        assertThat(cs.getOrCreateSession(activeApptId, docUserId)).isNotNull();

        ReflectionTestUtils.setField(cs, "transactionManager", null);
        when(sessRepo.findByAppointmentId(activeApptId)).thenReturn(Optional.empty(), Optional.empty(), Optional.of(videoSess));
        assertThat(cs.getOrCreateSession(activeApptId, docUserId)).isNotNull();

        assertThatThrownBy(() -> cs.pushSignal(activeApptId, null)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(activeApptId, new ConsultationSignalMessage(" ", patId, "P", "{}", 1L))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(activeApptId, new ConsultationSignalMessage("BAD", patId, "P", "{}", 1L))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(activeApptId, new ConsultationSignalMessage("CHAT", patId, "P", null, 1L))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(activeApptId, new ConsultationSignalMessage("CHAT", patId, "P", "x".repeat(70000), 1L))).isInstanceOf(BusinessRuleException.class);

        StringRedisTemplate rt = mock(StringRedisTemplate.class);
        when(rt.opsForZSet()).thenThrow(new RuntimeException("redis down"));
        ReflectionTestUtils.setField(cs, "redisTemplate", rt);
        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", activeApptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "not json", 10L));
        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", activeApptId, new ConsultationSignalMessage("TRANSCRIPT_CHUNK", patId, "DOCTOR", "{\"text\":\"Take paracetamol\",\"speaker\":\"Dr. A\",\"time\":\"10:05\"}", 20L));
        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", activeApptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "{\"text\":\"Fever for 3 days\",\"sender\":\"Pat\"}", 30L));
        String transcript = ReflectionTestUtils.invokeMethod(cs, "buildTranscriptFromDialogue", activeApptId, "Pat", "Dr. A");
        assertThat(transcript).contains("Take paracetamol").contains("Fever for 3 days").contains("not json");
        assertThat(cs.pollSignals(activeApptId, docUserId, 0L)).isEmpty();
        assertThat((String) ReflectionTestUtils.invokeMethod(ConsultationService.class, "firstNonBlank", new Object[]{new String[]{"", null}})).isNull();

        String longTranscript = "\n\nhello doctor\nPat (PATIENT): Fever\nPat (PATIENT): Fever\n"
                + "Dr (DOCTOR): " + "A".repeat(160) + "\nPt (PATIENT): Cough\nPt (PATIENT): Fatigue\nPt (PATIENT): Headache";
        @SuppressWarnings("unchecked")
        List<String> condensed = ReflectionTestUtils.invokeMethod(ConsultationService.class, "condenseDialoguePoints", longTranscript);
        assertThat(condensed).hasSize(4);

        // PatientHistorySummaryService: AI success & fallback + null patient + parseSymptoms bad JSON
        ConsultationSessionRepository csRepo2 = mock(ConsultationSessionRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        PatientHistorySummaryService phs = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, triageRepo, csRepo2, rxRepo, itemRepo, new ObjectMapper());
        ReflectionTestUtils.setField(phs, "aiServiceUrl", "http://ai-test");
        RestClient.Builder rcBuilder = RestClient.builder();
        MockRestServiceServer mockServer = MockRestServiceServer.bindTo(rcBuilder).build();
        ReflectionTestUtils.setField(phs, "restClient", rcBuilder.build());

        UUID curApptId = UUID.randomUUID();
        UUID prevApptId = UUID.randomUUID();
        Appointment curAppt = Appointment.builder().id(curApptId).patientId(patId).doctorId(docId).slotId(slot1Id)
                .assessmentId(UUID.randomUUID()).chiefComplaint("Chest pain").status(AppointmentStatus.BOOKED).build();
        Appointment prevAppt = Appointment.builder().id(prevApptId).patientId(patId).doctorId(docId).slotId(slot2Id)
                .status(AppointmentStatus.COMPLETED).createdAt(OffsetDateTime.now().minusDays(10)).build();
        when(apptRepo.findById(curApptId)).thenReturn(Optional.of(curAppt));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(curAppt, prevAppt));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findAllById(any())).thenReturn(List.of(newSlot));
        when(csRepo2.findByAppointmentIdIn(any())).thenReturn(List.of(
                ConsultationSession.builder().appointmentId(prevApptId).summaryDoctorAdvice("Rest").build()));
        UUID rxId = UUID.randomUUID();
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                Prescription.builder().id(rxId).appointmentId(prevApptId).status(PrescriptionStatus.SIGNED).build(),
                Prescription.builder().id(UUID.randomUUID()).appointmentId(prevApptId).status(PrescriptionStatus.VOIDED).build()));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(rxId)).thenReturn(List.of(
                PrescriptionItem.builder().drugName("Paracetamol").dose("").build()));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                TriageAssessment.builder().id(curAppt.getAssessmentId()).patientId(patId).chiefComplaint("C").symptomsJson("bad json")
                        .durationDays(2).painLevel(4).urgency(Urgency.ROUTINE).rationale("ok").createdAt(OffsetDateTime.now()).build()));
        when(userRepo.findById(patId)).thenReturn(Optional.empty());

        mockServer.expect(requestTo("http://ai-test/summarize-patient-history"))
                .andRespond(withSuccess("{\"plain_language_summary\":\"AI ok\",\"key_highlights\":[\"h1\"],\"ai_powered\":true,\"disclaimer\":\"\"}", MediaType.APPLICATION_JSON));
        PatientHistorySummaryResponse aiOk = phs.getPreVisitSummary(docUserId, curApptId);
        assertThat(aiOk.aiPowered()).isTrue();
        mockServer.verify();

        mockServer.reset();
        mockServer.expect(requestTo("http://ai-test/summarize-patient-history")).andRespond(withServerError());
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("A").dateOfBirth(LocalDate.of(1990, 1, 1))
                .gender("PREFER_NOT_TO_SAY").build()));
        PatientHistorySummaryResponse aiFail = phs.getPreVisitSummary(docUserId, curApptId);
        assertThat(aiFail.aiPowered()).isFalse();

        // AdminExportService: csvCell edge cases + streamTransactionsCsv with null status & missing patient/doc
        assertThat(AdminExportService.csvCell(null)).isEmpty();
        assertThat(AdminExportService.csvCell("-45.50")).isEqualTo("-45.50");
        assertThat(AdminExportService.csvCell("=CMD")).isEqualTo("'=CMD");
        assertThat(AdminExportService.csvCell("+1")).isEqualTo("'+1");
        assertThat(AdminExportService.csvCell("@a")).isEqualTo("'@a");
        assertThat(AdminExportService.csvCell("-bad")).isEqualTo("'-bad");
        assertThat(AdminExportService.csvCell("\tx")).isEqualTo("'\tx");
        assertThat(AdminExportService.csvCell("a,b\"c\nd")).contains("\"");
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        when(poRepo.findByCreatedAtBetween(any(), any(), any(Pageable.class)))
                .thenReturn(new PageImpl<>(List.of(PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).build())));
        AdminExportService aes = new AdminExportService(apptRepo, poRepo, userRepo, docRepo, slotRepo, mock(EntityManager.class));
        StringWriter csvOut = new StringWriter();
        aes.streamTransactionsCsv(null, null, null, csvOut);
        assertThat(csvOut.toString()).contains("Unknown Patient");

        // RedisSlotReservationService edge branches
        RedisSlotReservationService rsr = new RedisSlotReservationService();
        assertThat(rsr.acquireHold(null, patId, null).success()).isFalse();
        assertThat(rsr.acquireHold(slot1Id, null, null).success()).isFalse();
        assertThat(rsr.isSlotAvailableForPatient(null, patId)).isFalse();
        assertThat(rsr.getHoldMetadata(null, patId).onHold()).isFalse();
        assertThat(rsr.acquireHold(slot1Id, patId, 300L).success()).isTrue();
        assertThat(rsr.acquireHold(slot1Id, patId, null).success()).isTrue();
        assertThat(rsr.acquireHold(slot1Id, UUID.randomUUID(), null).success()).isFalse();
        assertThat(rsr.getHoldMetadata(slot1Id, patId).heldByYou()).isTrue();
        assertThat(rsr.isSlotAvailableForPatient(slot1Id, null)).isFalse();

        when(rt.opsForValue()).thenThrow(new RuntimeException("redis down"));
        ReflectionTestUtils.setField(rsr, "redisTemplate", rt);
        assertThat(rsr.acquireHold(slot2Id, patId, 60L).success()).isTrue();
        assertThat(rsr.isSlotAvailableForPatient(slot2Id, patId)).isTrue();
        assertThat(rsr.getHoldMetadata(slot2Id, patId).onHold()).isTrue();

        StringRedisTemplate rt2 = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> vOps2 = mock(ValueOperations.class);
        when(rt2.opsForValue()).thenReturn(vOps2);
        ReflectionTestUtils.setField(rsr, "redisTemplate", rt2);
        when(vOps2.get(anyString())).thenReturn("");
        assertThat(rsr.isSlotAvailableForPatient(slot2Id, patId)).isTrue();
        when(vOps2.get(anyString())).thenReturn(patId.toString());
        when(rt2.getExpire(anyString())).thenReturn(-1L);
        assertThat(rsr.getHoldMetadata(slot2Id, patId).remainingSeconds()).isEqualTo(0L);

        // FileStorageService: traversal, missing file, non-owner delete, IOException on non-empty dir delete
        TriageAttachmentRepository attRepo = mock(TriageAttachmentRepository.class);
        FileStorageService fss = new FileStorageService(tempDir.toString(), "pulsecare", attRepo, Optional.empty());
        when(attRepo.save(any())).thenAnswer(inv -> {
            TriageAttachment a = inv.getArgument(0);
            a.setId(UUID.randomUUID());
            return a;
        });
        MockMultipartFile plain = new MockMultipartFile("file", "", null, "data".getBytes());
        assertThat(fss.storeFile(patId, plain, "  ", null, null).fileCategory()).isEqualTo("SYMPTOM_IMAGE");
        assertThatThrownBy(() -> fss.loadAsResource("../secret.txt")).isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> fss.loadAsResource("does-not-exist.pdf")).isInstanceOf(ResourceNotFoundException.class);

        UUID attId = UUID.randomUUID();
        Path nonEmptyDir = tempDir.resolve("nonempty-dir");
        Files.createDirectories(nonEmptyDir);
        Files.writeString(nonEmptyDir.resolve("child.txt"), "x");
        when(attRepo.findById(attId)).thenReturn(Optional.of(
                TriageAttachment.builder().id(attId).patientId(patId).storedFileName("nonempty-dir").build()));
        assertThatThrownBy(() -> fss.deleteAttachment(UUID.randomUUID(), attId, false)).isInstanceOf(AccessDeniedException.class);
        fss.deleteAttachment(patId, attId, true); // triggers DirectoryNotEmptyException catch cleanly

        // PrescriptionPdfService joinTimings & PharmacyInvoicePdfService minimal items
        assertThat((String) ReflectionTestUtils.invokeMethod(PrescriptionPdfService.class, "joinTimings", (List<MealTiming>) null)).isEmpty();
        assertThat((String) ReflectionTestUtils.invokeMethod(PrescriptionPdfService.class, "joinTimings", List.of(MealTiming.UNSPECIFIED))).isEmpty();
        assertThat((String) ReflectionTestUtils.invokeMethod(PrescriptionPdfService.class, "joinTimings", List.of(MealTiming.AFTER_LUNCH))).isEqualTo("after lunch");
        assertThat((String) ReflectionTestUtils.invokeMethod(PrescriptionPdfService.class, "joinTimings", List.of(MealTiming.BEFORE_BREAKFAST, MealTiming.AT_BEDTIME)))
                .isEqualTo("before breakfast and at bedtime");
        assertThat((String) ReflectionTestUtils.invokeMethod(PrescriptionPdfService.class, "joinTimings", List.of(MealTiming.BEFORE_BREAKFAST, MealTiming.AFTER_LUNCH, MealTiming.AT_BEDTIME)))
                .isEqualTo("before breakfast, after lunch, and at bedtime");
        byte[] rxPdf = new PrescriptionPdfService().render(new PrescriptionResponse(
                UUID.randomUUID(), apptId, patId, "Pat", docId, "Dr. A", null, "", "",
                PrescriptionStatus.SIGNED, OffsetDateTime.now(), null, null, null, null, null,
                List.of(), OffsetDateTime.now(), OffsetDateTime.now()));
        assertThat(rxPdf).isNotEmpty();

        byte[] pharmPdf = new PharmacyInvoicePdfService().generateInvoicePdf(PharmacyCommerceOrder.builder()
                .orderNumber("PC-1").subtotalPaise(null).discountPaise(null).deliveryFeePaise(null).totalPaise(null)
                .items(new ArrayList<>(List.of(PharmacyCommerceOrderItem.builder().medicineName("Med").unitPricePaise(null).quantity(1).build())))
                .build());
        assertThat(pharmPdf).isNotEmpty();

        // PharmacyCommerceOrderService null req, blank order, wrong user, valid/invalid signature
        PharmacyCommerceOrderRepository pcoRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCommerceOrderService pcos = new PharmacyCommerceOrderService(
                pcoRepo, cartRepo, mock(PharmacyCartItemRepository.class), mock(MedicineRepository.class),
                userRepo, rxRepo, null);
        ReflectionTestUtils.setField(pcos, "razorpayKeyId", "rzp_live_1");
        ReflectionTestUtils.setField(pcos, "razorpayKeySecret", "sec_1");
        ReflectionTestUtils.setField(pcos, "activeProfile", "prod");
        assertThatThrownBy(() -> pcos.verifyPayment(patId, null)).isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest(" ", "p", "s"))).isInstanceOf(IllegalArgumentException.class);
        PharmacyCommerceOrder pOrder = PharmacyCommerceOrder.builder().id(UUID.randomUUID()).userId(patId)
                .orderNumber("ORD-1").razorpayOrderId("order_real_ph").paymentStatus(CommercePaymentStatus.PENDING)
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT).items(new ArrayList<>()).build();
        when(pcoRepo.findByRazorpayOrderIdForUpdate("order_real_ph")).thenReturn(Optional.of(pOrder));
        when(pcoRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThatThrownBy(() -> pcos.verifyPayment(UUID.randomUUID(), new VerifyPharmacyPaymentRequest("order_real_ph", "p1", "s1")))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest("order_real_ph", "pay_real", "bad_sig")))
                .isInstanceOf(IllegalArgumentException.class);
        assertThat(pOrder.getOrderStatus()).isEqualTo(CommerceOrderStatus.CANCELLED);
    }
}

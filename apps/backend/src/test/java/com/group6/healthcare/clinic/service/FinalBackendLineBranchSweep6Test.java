package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.controller.FileController;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorReviewRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.MinioStorageService;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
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
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.group6.healthcare.user.service.ComplianceService;
import com.razorpay.RazorpayClient;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.core.io.FileSystemResource;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.test.util.ReflectionTestUtils;

import java.math.BigDecimal;
import java.net.http.HttpClient;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyDouble;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalBackendLineBranchSweep6Test {

    @Test
    void profileFileComplianceAppointmentConsultationAndRedisBranches(@TempDir Path tempDir) throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID slot2Id = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        UserRepository userRepo = mock(UserRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        FileStorageService fsMock = mock(FileStorageService.class);

        // 1. PatientProfileController all-null update clears all 12 null-check branches
        User user = User.builder().id(patId).email("p@e.com").fullName("Pat").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(user));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        PatientProfileController ppc = new PatientProfileController(userRepo);
        AppUserPrincipal patPrincipal = new AppUserPrincipal(patId, "p@e.com", "h", "PATIENT", true);
        AppUserPrincipal adminPrincipal = new AppUserPrincipal(UUID.randomUUID(), "a@e.com", "h", "ADMIN", true);
        assertThat(ppc.update(patPrincipal, new UpdatePatientProfileRequest(
                null, null, null, null, null, null, null, null, null, null, null, null, null))
                .data().fullName()).isEqualTo("Pat");

        // 2. FileController real file with unknown ext + ADMIN role + same-patient role
        Path unknownExt = tempDir.resolve("scan.pulsecare_unknown_ext");
        Files.writeString(unknownExt, "data");
        when(fsMock.loadAsResource("scan.pulsecare_unknown_ext")).thenReturn(new FileSystemResource(unknownExt));
        FileController fc = new FileController(fsMock, docRepo, apptRepo);
        assertThat(fc.getFile("scan.pulsecare_unknown_ext").getStatusCode().value()).isEqualTo(200);
        assertThat(fc.getPatientAttachments(patPrincipal, patId).success()).isTrue();
        assertThat(fc.getPatientAttachments(adminPrincipal, patId).success()).isTrue();

        // 3. ComplianceService empty appts line 102 & CONFIRMED/CANCELLED deleteAccount
        ComplianceService comp = new ComplianceService(userRepo, mock(RefreshTokenRepository.class), apptRepo, sessRepo,
                slotRepo, docRepo, rxRepo, triageRepo, mock(TriageAttachmentRepository.class), mock(DoctorReviewRepository.class));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        assertThat(comp.exportUserData(patId).consultationSessions()).isEmpty();
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                Appointment.builder().id(UUID.randomUUID()).patientId(patId).slotId(slotId).status(AppointmentStatus.CONFIRMED).build(),
                Appointment.builder().id(UUID.randomUUID()).patientId(patId).slotId(slot2Id).status(AppointmentStatus.CANCELLED).build()));
        comp.deleteAccount(patId);

        // 4. AppointmentService remaining null-slotAt, open-window save, video session branches
        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsMock);
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. K").specialty("Med").build();
        DoctorSlot futureSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(4)).booked(false).build();
        DoctorSlot nullAtSlot = DoctorSlot.builder().id(slot2Id).doctorId(docId).slotAt(null).booked(false).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(futureSlot));
        when(slotRepo.findForUpdate(slot2Id)).thenReturn(Optional.of(nullAtSlot));
        when(apptRepo.save(any())).thenAnswer(inv -> {
            Appointment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(apptId);
            if (a.getOriginalWindowEnd() == null) a.setOriginalWindowEnd(OffsetDateTime.now().plusHours(1));
            return a;
        });
        ReflectionTestUtils.setField(apptSvc, "appointmentWindowRepository", winRepo);
        ReflectionTestUtils.setField(apptSvc, "notificationService", mock(UserNotificationService.class));
        when(winRepo.findByDoctorIdAndWindowStartAndWindowEnd(any(), any(), any())).thenReturn(Optional.empty());
        when(winRepo.save(any())).thenAnswer(inv -> { AppointmentWindow w = inv.getArgument(0); if (w.getId() == null) w.setId(UUID.randomUUID()); return w; });
        when(winRepo.findForUpdate(any())).thenReturn(Optional.empty());
        when(userRepo.findById(patId)).thenReturn(Optional.empty()); // triggers patient == null in book()
        assertThat(apptSvc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, null)).status())
                .isEqualTo(AppointmentStatus.BOOKED);

        // doctorAction remaining COMPLETE / NO_SHOW / OVERRIDE branches
        Appointment a1 = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slot2Id)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE)
                .originalWindowStart(OffsetDateTime.now()).originalWindowEnd(OffsetDateTime.now().plusHours(1)).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(a1));
        when(slotRepo.findById(slot2Id)).thenReturn(Optional.of(nullAtSlot));
        ReflectionTestUtils.setField(apptSvc, "consultationSessionRepository", sessRepo);
        ConsultationSession waitWithFields = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .status(ConsultationSessionStatus.WAITING).summaryChiefComplaint("CC").summaryDoctorAdvice("Adv").build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(waitWithFields));
        apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "NoteX"));

        a1.setStatus(AppointmentStatus.BOOKED);
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null));

        a1.setStatus(AppointmentStatus.BOOKED);
        apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, "late"));
        a1.setStatus(AppointmentStatus.BOOKED);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        // reschedule with null slotAt & bookFollowUp with null slotAt & null redis
        a1.setStatus(AppointmentStatus.CONFIRMED);
        a1.setSlotId(slotId);
        futureSlot.setBooked(true);
        DoctorSlot futureSlot2 = DoctorSlot.builder().id(slot2Id).doctorId(docId).slotAt(null).booked(false).build();
        when(slotRepo.findForUpdate(slot2Id)).thenReturn(Optional.of(futureSlot2));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(futureSlot));
        assertThat(apptSvc.reschedule(patId, apptId, slot2Id).slotId()).isEqualTo(slot2Id);

        a1.setStatus(AppointmentStatus.COMPLETED);
        futureSlot2.setBooked(false);
        assertThat(apptSvc.bookFollowUp(patId, apptId, slot2Id, ConsultationType.IN_PERSON).status()).isEqualTo(AppointmentStatus.BOOKED);
        a1.setStatus(AppointmentStatus.CANCELLED);
        assertThat(apptSvc.get(apptId, patId).status()).isEqualTo(AppointmentStatus.CANCELLED);
        when(slotRepo.findAllById(any())).thenReturn(List.of(futureSlot2));
        assertThat(apptSvc.hydrateList(List.of(a1))).hasSize(1);

        // 5. ConsultationService remaining branches (null zSet, null rangeByScore, null fields in start/end/dialogue)
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(futureSlot));
        when(slotRepo.findById(slot2Id)).thenReturn(Optional.of(nullAtSlot));
        a1.setConsultationType(ConsultationType.VIDEO);
        a1.setStatus(AppointmentStatus.CONFIRMED);
        a1.setSlotId(null);
        ConsultationSession schSess = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .roomId("r").status(ConsultationSessionStatus.SCHEDULED).startedAt(OffsetDateTime.now()).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(schSess));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        ReflectionTestUtils.setField(cs, "notificationService", mock(UserNotificationService.class));
        // ensureNotTerminatedOrCancelled hits isSlotElapsed(null) via getDialogueHistory without NPEing getOrCreateSession
        a1.setSlotId(slot2Id);
        assertThat(cs.getDialogueHistory(apptId, patId)).isEmpty();
        a1.setSlotId(slotId);
        futureSlot.setSlotAt(OffsetDateTime.now().plusMinutes(5));
        assertThat(cs.startConsultation(apptId, docUserId).status()).isEqualTo(ConsultationSessionStatus.WAITING);
        a1.setStatus(AppointmentStatus.BOOKED);
        assertThat(cs.startConsultation(apptId, docUserId).status()).isEqualTo(ConsultationSessionStatus.IN_PROGRESS);
        schSess.setStatus(ConsultationSessionStatus.COMPLETED);
        assertThatThrownBy(() -> cs.startConsultation(apptId, docUserId)).isInstanceOf(BusinessRuleException.class);

        StringRedisTemplate rtNullZset = mock(StringRedisTemplate.class);
        when(rtNullZset.opsForZSet()).thenReturn(null);
        ReflectionTestUtils.setField(cs, "redisTemplate", rtNullZset);
        assertThat(cs.pollSignals(apptId, docUserId, 0L)).isEmpty();
        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", apptId,
                new ConsultationSignalMessage("CHAT", patId, "PATIENT", "{\"sender\":\"S\",\"text\":\"Hi\"}", 10L));
        assertThat(cs.getDialogueHistory(apptId, patId)).hasSize(1);

        StringRedisTemplate rtNullRange = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ZSetOperations<String, String> zEmpty = mock(ZSetOperations.class);
        when(rtNullRange.opsForZSet()).thenReturn(zEmpty);
        when(zEmpty.rangeByScore(anyString(), anyDouble(), anyDouble())).thenReturn(null);
        doThrow(new RuntimeException("del fail")).when(rtNullRange).delete(anyString());
        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", apptId,
                new ConsultationSignalMessage("TRANSCRIPT_CHUNK", patId, "DOCTOR", "{\"text\":\"ok\",\"speaker\":\" \",\"time\":\"\"}", 20L));
        ReflectionTestUtils.setField(cs, "redisTemplate", rtNullRange);
        assertThat(cs.pollSignals(apptId, docUserId, 0L)).isEmpty();
        assertThat(cs.getDialogueHistory(apptId, patId)).hasSize(2);
        String txText = ReflectionTestUtils.invokeMethod(cs, "buildTranscriptFromDialogue", apptId, "Pat", "Dr");
        assertThat(txText).contains("Hi").contains("ok");
        assertThat((List<?>) ReflectionTestUtils.invokeMethod(ConsultationService.class, "condenseDialoguePoints", (String) null)).isEmpty();
        schSess.setStatus(ConsultationSessionStatus.WAITING);
        cs.endConsultation(apptId, docUserId, new ConsultationEndRequest(null, null, null, null, null));

        // 6. RedisSlotReservationService missing Redis branches (null remainingTtl, null/blank holder, purge/release true/false/throws)
        RedisSlotReservationService rsr = new RedisSlotReservationService();
        StringRedisTemplate rt = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        when(rt.opsForValue()).thenReturn(vOps);
        ReflectionTestUtils.setField(rsr, "redisTemplate", rt);
        when(vOps.setIfAbsent(anyString(), anyString(), any())).thenReturn(false);
        when(vOps.get(anyString())).thenReturn(UUID.randomUUID().toString());
        when(rt.getExpire(anyString())).thenReturn(null);
        assertThat(rsr.acquireHold(slotId, patId, 100L).remainingHoldSeconds()).isEqualTo(0L);
        when(vOps.get(anyString())).thenReturn(null);
        assertThat(rsr.isSlotAvailableForPatient(slotId, patId)).isTrue();
        assertThat(rsr.getHoldMetadata(slotId, patId).onHold()).isFalse();
        when(vOps.get(anyString())).thenReturn("");
        assertThat(rsr.getHoldMetadata(slotId, patId).onHold()).isFalse();
        when(rt.delete(anyString())).thenReturn(false).thenReturn(true);
        assertThat(rsr.purgeAnyHold(null)).isFalse();
        assertThat(rsr.purgeAnyHold(slotId)).isFalse();
        assertThat(rsr.purgeAnyHold(slotId)).isTrue();
        assertThat(rsr.releaseHold(null, patId)).isFalse();
        assertThat(rsr.releaseHold(slotId, null)).isFalse();
        when(rt.execute(any(org.springframework.data.redis.core.script.RedisScript.class), anyList(), any())).thenReturn(0L).thenReturn(1L);
        assertThat(rsr.releaseHold(slotId, patId)).isFalse();
        assertThat(rsr.releaseHold(slotId, patId)).isTrue();

        // 7. PrescriptionService null license branches & AdminDashboard null fields
        PrescriptionService rxSvc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).fullName("D").registrationNumber(" ").build()));
        Prescription signed = Prescription.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .status(PrescriptionStatus.SIGNED).build();
        when(rxRepo.findById(signed.getId())).thenReturn(Optional.of(signed));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(signed.getId())).thenReturn(List.of(
                PrescriptionItem.builder().id(UUID.randomUUID()).drugName("D").mealTimingCsv("UNSPECIFIED").build()));
        assertThat(rxSvc.get(signed.getId(), patId, null).doctorLicense()).startsWith("NMC/SMC-");
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThat(rxSvc.get(signed.getId(), patId, null).doctorLicense()).isEqualTo("NMC/SMC-VERIFIED");
    }

    @Test
    void paymentWhatsAppEmailRefundAndPharmacyRemainingBranches() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        // 1. PaymentService null inputs & null snapshot fields
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PdfReceiptGeneratorService pdfSvc = new PdfReceiptGeneratorService();
        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, null);
        paySvc.setCredentials(null, "sec");
        when(poRepo.save(any())).thenAnswer(inv -> { PaymentOrder o = inv.getArgument(0); if (o.getId() == null) o.setId(UUID.randomUUID()); return o; });
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("N").email("e@x.com").phone("123").build()));
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(500L, null, null, null, null, null, null, null), patId)).isNotNull();
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(500L, null, null, null, null, null, null, null), null)).isNotNull();

        PaymentOrder livePo = PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .razorpayOrderId("order_nulls").amountPaise(500L).currency("INR").status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_nulls")).thenReturn(Optional.of(livePo));
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_nulls", null, null)))
                .isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_nulls", "pay_real", "sandbox_signature")))
                .isInstanceOf(IllegalArgumentException.class);
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName(null).email(null).phone(null).build()));
        assertThat(paySvc.resolveSnapshot(livePo).patientName()).isEqualTo("PulseCare Patient");

        // 2. PaymentReceiptEmailService & WhatsApp partial branches
        PaymentReceiptEmailService pre = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(pre, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(pre, "mailPassword", "pw");
        ReflectionTestUtils.setField(pre, "pdfGeneratorService", pdfSvc);
        ReflectionTestUtils.setField(pre, "minioStorageService", mock(MinioStorageService.class));
        ReflectionTestUtils.setField(pre, "auditService", mock(NotificationAuditService.class));
        JavaMailSender jms = mock(JavaMailSender.class);
        when(jms.createMimeMessage()).thenReturn(new JavaMailSenderImpl().createMimeMessage());
        ReflectionTestUtils.setField(pre, "mailSender", jms);
        pre.onPaymentSuccess(new PaymentSuccessEvent(apptId, null, "P", "D", 100L, "INR", "p_n", "o_n", Instant.now(), null, "T"));
        ReflectionTestUtils.setField(pre, "mailUsername", null);
        pre.init();
        pre.onPaymentSuccess(new PaymentSuccessEvent(apptId, "u@e.com", "P", "D", 100L, "INR", "p_m", "o_m", Instant.now(), null, "T"));

        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        ReflectionTestUtils.setField(wa, "provider", "meta");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "t");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", null); // exercises hasMeta branch 124
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "s");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", null); // exercises hasTwilio branch 127
        PaymentSuccessEvent waEvt = new PaymentSuccessEvent(apptId, "u@e.com", "P", "D", 100L, "INR", "p", "o", Instant.now(), "+9199", null);
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();

        ReflectionTestUtils.setField(wa, "twilioAuthToken", "a");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", null); // 128
        assertThat(wa.sendPaymentReceipt(waEvt)).isFalse();

        // 3. RefundService null client & sandbox_/test_ paymentId & null slot/order edge branches
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        PaymentService paySvcMock = mock(PaymentService.class);
        RefundService refSvc = new RefundService(apptRepo, slotRepo, mock(DoctorRepository.class), poRepo, refRepo,
                mock(NotificationAuditService.class), paySvcMock);
        when(refRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(paySvcMock.getRazorpayClient()).thenReturn(null);
        Appointment aRef = Appointment.builder().id(apptId).patientId(patId).slotId(UUID.randomUUID())
                .status(AppointmentStatus.BOOKED).createdAt(OffsetDateTime.now()).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(aRef));
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(
                PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).razorpayOrderId("ord")
                        .razorpayPaymentId("sandbox_pay").amountPaise(50000L).status(PaymentOrder.Status.PAID).build()));
        assertThat(refSvc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest(null, 30.0)).refundStatus())
                .isEqualTo("PROCESSED");

        aRef.setStatus(AppointmentStatus.CONFIRMED);
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(
                PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).razorpayOrderId("ord")
                        .razorpayPaymentId("test_pay").amountPaise(50000L).status(PaymentOrder.Status.PAID).build()));
        assertThat(refSvc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("x", 30.0)).refundPercentage())
                .isEqualTo(100);

        // 4. PharmacyCommerceOrderService remaining discountedPrice == pricePaise & null pay/sig verify
        PharmacyCommerceOrderRepository pcoRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cartRepo = mock(PharmacyCartRepository.class);
        PharmacyCommerceOrderService pcos = new PharmacyCommerceOrderService(
                pcoRepo, cartRepo, mock(PharmacyCartItemRepository.class), mock(MedicineRepository.class),
                userRepo, mock(PrescriptionRepository.class), new PharmacyInvoicePdfService());
        PharmacyCommerceOrder pOrd = PharmacyCommerceOrder.builder().id(UUID.randomUUID()).userId(patId)
                .orderNumber("P1").razorpayOrderId("order_real_z").paymentStatus(CommercePaymentStatus.PENDING)
                .orderStatus(CommerceOrderStatus.PENDING_PAYMENT).items(new ArrayList<>()).build();
        when(pcoRepo.findByRazorpayOrderIdForUpdate("order_real_z")).thenReturn(Optional.of(pOrd));
        when(pcoRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        ReflectionTestUtils.setField(pcos, "razorpayKeySecret", "sec");
        ReflectionTestUtils.setField(pcos, "razorpayKeyId", "rzp_live");
        ReflectionTestUtils.setField(pcos, "activeProfile", "prod");
        assertThatThrownBy(() -> pcos.verifyPayment(patId, new VerifyPharmacyPaymentRequest("order_real_z", null, null)))
                .isInstanceOf(IllegalArgumentException.class);

        // 5. AuthEmailService blank mailUsername branch 51 & mailFrom null branch 59
        AuthEmailService aes = new AuthEmailService();
        ReflectionTestUtils.setField(aes, "mailSender", jms);
        ReflectionTestUtils.setField(aes, "mailUsername", "   ");
        ReflectionTestUtils.setField(aes, "mailFrom", null);
        ReflectionTestUtils.setField(aes, "appBaseUrl", "https://app.test");
        ReflectionTestUtils.setField(aes, "productName", "PulseCare");
        aes.sendPasswordResetEmail(User.builder().id(patId).email("p@e.com").build(), "tok", 15);
    }
}

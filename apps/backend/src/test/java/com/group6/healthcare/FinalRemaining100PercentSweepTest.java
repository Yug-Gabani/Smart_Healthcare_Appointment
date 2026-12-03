package com.group6.healthcare;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.AuthService;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.clinic.service.DoctorProfileService;
import com.group6.healthcare.clinic.service.DoctorService;
import com.group6.healthcare.clinic.service.EarlyInvitationService;
import com.group6.healthcare.clinic.service.FileStorageService;
import com.group6.healthcare.clinic.service.PatientHistorySummaryService;
import com.group6.healthcare.clinic.service.PrescriptionPdfService;
import com.group6.healthcare.clinic.service.QueueEmailService;
import com.group6.healthcare.clinic.service.RedisSlotReservationService;
import com.group6.healthcare.clinic.service.SlotGeneratorService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentOutbox;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.NotificationAuditLogRepository;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.OutboxPublisherService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import com.group6.healthcare.pharmacy.dto.VerifyPharmacyPaymentRequest;
import com.group6.healthcare.pharmacy.repository.MedicineRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartItemRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCommerceOrderRepository;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.Address;
import jakarta.mail.Session;
import jakarta.mail.internet.MimeMessage;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.mockito.Mockito;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.web.client.RestClient;

import javax.net.ssl.X509TrustManager;
import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.time.Instant;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalRemaining100PercentSweepTest {

    @Test
    void coversRemainingAuthEmailQueueEmailAndRateLimitBranches() throws Exception {
        User u = User.builder().id(UUID.randomUUID()).email("p@e.com").fullName("Pat User").enabled(true).build();

        // AuthEmailService remaining catch/branch lines
        AuthEmailService emailSvc = new AuthEmailService();
        JavaMailSender mailSender = mock(JavaMailSender.class);
        ReflectionTestUtils.setField(emailSvc, "mailSender", mailSender);
        ReflectionTestUtils.setField(emailSvc, "mailFrom", "no-reply@pulsecare.app");
        ReflectionTestUtils.setField(emailSvc, "appBaseUrl", "https://app.test");
        ReflectionTestUtils.setField(emailSvc, "productName", "PulseCare");

        ReflectionTestUtils.setField(emailSvc, "mailUsername", null);
        emailSvc.sendPasswordResetEmail(u, "t1", 60);
        emailSvc.sendPasswordResetOtpEmail(u, "111222", 10);

        MimeMessage otpSpy = Mockito.spy(new MimeMessage((Session) null));
        doThrow(new jakarta.mail.MessagingException("setFrom err")).doNothing().when(otpSpy).setFrom(any(Address.class));
        when(mailSender.createMimeMessage()).thenReturn(otpSpy);
        ReflectionTestUtils.setField(emailSvc, "mailUsername", "smtp@e.com");
        ReflectionTestUtils.setField(emailSvc, "mailFrom", null);
        emailSvc.sendPasswordResetOtpEmail(u, "123456", 10);
        emailSvc.sendPasswordResetEmail(u, "t2", 60);
        MimeMessage resetNullFrom = Mockito.spy(new MimeMessage((Session) null));
        when(mailSender.createMimeMessage()).thenReturn(resetNullFrom);
        emailSvc.sendPasswordResetOtpEmail(u, "654321", 10);

        // QueueEmailService setFrom fallback lines 61-62
        QueueEmailService qes = new QueueEmailService();
        MimeMessage qSpy = Mockito.spy(new MimeMessage((Session) null));
        doThrow(new jakarta.mail.MessagingException("setFrom err")).doNothing().when(qSpy).setFrom(any(Address.class));
        JavaMailSender qMail = mock(JavaMailSender.class);
        when(qMail.createMimeMessage()).thenReturn(qSpy);
        ReflectionTestUtils.setField(qes, "mailSender", qMail);
        ReflectionTestUtils.setField(qes, "mailUsername", "smtp@e.com");
        ReflectionTestUtils.setField(qes, "mailFrom", "custom@e.com");
        ReflectionTestUtils.setField(qes, "appBaseUrl", "https://app.test");
        ReflectionTestUtils.setField(qes, "productName", "PulseCare");
        qes.sendQueueAlertEmail(u, "Subj", "Head", "Body", "/app", "Open");

        // AuthRateLimitService redis increment branches (1L, 2L, null)
        AuthRateLimitService rl = new AuthRateLimitService();
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        ReflectionTestUtils.setField(rl, "redisTemplate", redis);
        when(ops.increment("k")).thenReturn(1L).thenReturn(2L).thenReturn(null);
        assertThat((Long) ReflectionTestUtils.invokeMethod(rl, "increment", "k", java.time.Duration.ofMinutes(5))).isEqualTo(1L);
        assertThat((Long) ReflectionTestUtils.invokeMethod(rl, "increment", "k", java.time.Duration.ofMinutes(5))).isEqualTo(2L);
        assertThat((Long) ReflectionTestUtils.invokeMethod(rl, "increment", "k", java.time.Duration.ofMinutes(5))).isEqualTo(1L);

        // PasswordResetService confirmOtpReset missing hash lambda line 193
        UserRepository userRepo = mock(UserRepository.class);
        PasswordResetTokenRepository tokRepo = mock(PasswordResetTokenRepository.class);
        PasswordResetService prs = new PasswordResetService(
                userRepo, tokRepo, mock(RefreshTokenRepository.class), mock(PasswordEncoder.class), emailSvc);
        when(userRepo.findByEmailIgnoreCase("p@e.com")).thenReturn(Optional.of(u));
        when(tokRepo.findByTokenHash(anyString())).thenReturn(Optional.empty());
        assertThatThrownBy(() -> prs.confirmOtpReset("p@e.com", "999999", "New#1234"))
                .isInstanceOf(BusinessRuleException.class);
    }

    @Test
    void coversConsultationHistoryAppointmentAndClinicServiceBranches(@TempDir Path tempDir) throws Exception {
        UUID docId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. S").specialty("Cardio").build();
        User pat = User.builder().id(patId).fullName("Pat").email("p@e.com").gender("PREFER_NOT_TO_SAY").build();
        DoctorSlot pastSlot = DoctorSlot.builder().id(slotId).doctorId(docId)
                .slotAt(OffsetDateTime.now().plusMinutes(5)).booked(false).active(true).build();
        Appointment videoAppt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();

        // ConsultationService: createSessionSafely else DataIntegrityViolationException catch & orElseThrow lambda (247, 252)
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        ReflectionTestUtils.setField(cs, "restClient", mock(RestClient.class));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(pastSlot));
        when(userRepo.findById(patId)).thenReturn(Optional.of(pat));
        when(userRepo.findById(docUserId)).thenReturn(Optional.of(User.builder().id(docUserId).fullName(null).build()));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        when(sessRepo.saveAndFlush(any())).thenThrow(new DataIntegrityViolationException("race"));
        assertThatThrownBy(() -> cs.getOrCreateSession(apptId, docUserId))
                .isInstanceOf(ResourceNotFoundException.class);

        // ConsultationService inWindow false (>45m past & >15m future), notificationService == null, docName == null, condenseDialoguePoints branches
        pastSlot.setSlotAt(OffsetDateTime.now().minusMinutes(30));
        ConsultationSession activeSess = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1").status(ConsultationSessionStatus.SCHEDULED).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(activeSess));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThat(cs.getOrCreateSession(apptId, docUserId).canJoin()).isTrue();
        DoctorSlot tooFutureSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(2)).build();
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(tooFutureSlot));
        assertThat(cs.getOrCreateSession(apptId, docUserId).canJoin()).isFalse();
        Appointment completedElapsedAppt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.COMPLETED).build();
        ConsultationSession completedSess = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1").status(ConsultationSessionStatus.COMPLETED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(completedElapsedAppt));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(completedSess));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().minusMinutes(60)).build()));
        assertThat(cs.getOrCreateSession(apptId, docUserId).canJoin()).isFalse();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(activeSess));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(tooFutureSlot));
        assertThat(cs.startConsultation(apptId, docUserId).status()).isEqualTo(ConsultationSessionStatus.WAITING);
        UserNotificationService notifSvc = mock(UserNotificationService.class);
        ReflectionTestUtils.setField(cs, "notificationService", notifSvc);
        when(docRepo.findById(docId)).thenReturn(Optional.of(Doctor.builder().id(docId).userId(docUserId).fullName(null).build()));
        activeSess.setStatus(ConsultationSessionStatus.WAITING);
        assertThat(cs.startConsultation(apptId, docUserId).status()).isEqualTo(ConsultationSessionStatus.IN_PROGRESS);

        // buildTranscriptFromDialogue JSON error & null payload (line 747), condenseDialoguePoints edge branches (783, 786, 787, 794)
        @SuppressWarnings("unchecked")
        Map<UUID, List<ConsultationSignalMessage>> dQueues =
                (Map<UUID, List<ConsultationSignalMessage>>) ReflectionTestUtils.getField(cs, "dialogueQueues");
        dQueues.put(apptId, List.of(
                new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", null, 1L),
                new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", "{not-json", 2L)));
        String built = ReflectionTestUtils.invokeMethod(cs, "buildTranscriptFromDialogue", apptId, "Pat", "Dr");
        assertThat(built).contains("{not-json");
        @SuppressWarnings("unchecked")
        List<String> condensed = ReflectionTestUtils.invokeMethod(
                cs, "condenseDialoguePoints", "   \n(DOCTOR):   \nhello doctor\n(DOCTOR): Fever since morning\nValid clinical detail");
        assertThat(condensed).hasSize(3);

        // PatientHistorySummaryService missing doctor lambda (104), duplicate sessions merge (144), blank advice (169), gender null/blank/"PREFER_NOT_TO_SAY" (338)
        TriageAssessmentRepository triRepo = mock(TriageAssessmentRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository rxItemRepo = mock(PrescriptionItemRepository.class);
        PatientHistorySummaryService phs = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, triRepo, sessRepo, rxRepo, rxItemRepo, new ObjectMapper());
        ReflectionTestUtils.setField(phs, "restClient", mock(RestClient.class));
        UUID missingDocId = UUID.randomUUID();
        UUID prevApptId = UUID.randomUUID();
        Appointment curAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(missingDocId).slotId(slotId).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(curAppt));
        when(docRepo.findById(missingDocId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> phs.getPreVisitSummary(docUserId, apptId)).isInstanceOf(ResourceNotFoundException.class);

        curAppt.setDoctorId(docId);
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        Appointment prevAppt = Appointment.builder().id(prevApptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.COMPLETED).createdAt(OffsetDateTime.now().minusDays(2)).build();
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(curAppt, prevAppt));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findAllById(any())).thenReturn(List.of(tooFutureSlot));
        when(sessRepo.findByAppointmentIdIn(any())).thenReturn(List.of(
                ConsultationSession.builder().appointmentId(prevApptId).summaryDoctorAdvice(null).build(),
                ConsultationSession.builder().appointmentId(prevApptId).summaryDoctorAdvice("Rest").build()));
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        when(triRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        assertThat(phs.getPreVisitSummary(docUserId, apptId)).isNotNull();

        pat.setGender("   ");
        phs.getPreVisitSummary(docUserId, apptId);
        pat.setGender(null);
        phs.getPreVisitSummary(docUserId, apptId);

        // AppointmentService: inactive/booked slot guards (114-115, 506, 578), COMPLETE video branches (325, 332, 369), auto-expire edge (672)
        FileStorageService fss = new FileStorageService(tempDir.toString(), "f", mock(TriageAttachmentRepository.class), Optional.empty());
        AppointmentService as = new AppointmentService(apptRepo, docRepo, slotRepo, triRepo, userRepo, fss);
        BookingProperties bp = new BookingProperties();
        bp.setRequirePaidOrder(false);
        ReflectionTestUtils.setField(as, "bookingProperties", bp);
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(slotId).doctorId(docId).active(false).booked(false).slotAt(OffsetDateTime.now().plusDays(1)).build()));
        assertThatThrownBy(() -> as.book(patId, new BookAppointmentRequest(
                docId, slotId, null, ConsultationType.IN_PERSON, List.of(), null)))
                .isInstanceOf(ConflictException.class);
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(slotId).doctorId(docId).active(true).booked(true).slotAt(OffsetDateTime.now().plusDays(1)).build()));
        assertThatThrownBy(() -> as.book(patId, new BookAppointmentRequest(
                docId, slotId, null, ConsultationType.IN_PERSON, List.of(), null)))
                .isInstanceOf(ConflictException.class);

        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt));
        ConsultationSession endedSess = ConsultationSession.builder()
                .appointmentId(apptId).status(ConsultationSessionStatus.WAITING)
                .endedAt(OffsetDateTime.now()).summaryChiefComplaint("c").summaryDoctorAdvice("a").build();
        ReflectionTestUtils.setField(as, "consultationSessionRepository", sessRepo);
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(endedSess));
        when(apptRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(tooFutureSlot));
        as.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null));
        endedSess.setStatus(ConsultationSessionStatus.WAITING);
        endedSess.setSummaryDoctorAdvice(null);
        videoAppt.setStatus(AppointmentStatus.CONFIRMED);
        as.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "   "));
        as.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.EMERGENCY, "acute", "doctor note"));

        Appointment bookedAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).rescheduleCount(0).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(bookedAppt));
        UUID newSlotId = UUID.randomUUID();
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(newSlotId).doctorId(docId).active(false).booked(false).slotAt(OffsetDateTime.now().plusDays(2)).build()));
        assertThatThrownBy(() -> as.reschedule(patId, apptId, newSlotId)).isInstanceOf(ConflictException.class);
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(newSlotId).doctorId(docId).active(true).booked(true).slotAt(OffsetDateTime.now().plusDays(2)).build()));
        assertThatThrownBy(() -> as.reschedule(patId, apptId, newSlotId)).isInstanceOf(ConflictException.class);
        bookedAppt.setStatus(AppointmentStatus.COMPLETED);
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(newSlotId).doctorId(docId).active(false).booked(false).slotAt(OffsetDateTime.now().plusDays(2)).build()));
        assertThatThrownBy(() -> as.bookFollowUp(patId, apptId, newSlotId, ConsultationType.IN_PERSON)).isInstanceOf(ConflictException.class);
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(
                DoctorSlot.builder().id(newSlotId).doctorId(docId).active(true).booked(true).slotAt(OffsetDateTime.now().plusDays(2)).build()));
        assertThatThrownBy(() -> as.bookFollowUp(patId, apptId, newSlotId, ConsultationType.IN_PERSON)).isInstanceOf(ConflictException.class);

        // Auto-expire skips missing slot or future slotAt
        UUID s2 = UUID.randomUUID();
        Appointment aMissingSlot = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(UUID.randomUUID()).status(AppointmentStatus.BOOKED).build();
        Appointment aFutureAt = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(s2).status(AppointmentStatus.BOOKED).build();
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(aMissingSlot, aFutureAt));
        when(slotRepo.findAllById(any())).thenReturn(List.of(
                DoctorSlot.builder().id(s2).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(2)).build()));
        assertThat(as.listForPatient(patId)).hasSize(2);

        // FileStorageService blank/null originalFilename (92), RedisSlotReservationService 0/-1/null/>0 ttl (154), EarlyInvitation COMPLETED/NO_SHOW (46)
        TriageAttachmentRepository attRepo = mock(TriageAttachmentRepository.class);
        when(attRepo.save(any())).thenAnswer(inv -> { TriageAttachment t = inv.getArgument(0); t.setId(UUID.randomUUID()); return t; });
        FileStorageService localFss = new FileStorageService(tempDir.toString(), "folder", attRepo, Optional.empty());
        assertThat(localFss.storeFile(patId, new MockMultipartFile("f", "   ", "text/plain", "hi".getBytes()), "MRI", null, null)
                .fileName()).startsWith("attachment_");
        org.springframework.web.multipart.MultipartFile nullNameFile = mock(org.springframework.web.multipart.MultipartFile.class);
        when(nullNameFile.isEmpty()).thenReturn(false);
        when(nullNameFile.getOriginalFilename()).thenReturn(null);
        when(nullNameFile.getContentType()).thenReturn("text/plain");
        when(nullNameFile.getSize()).thenReturn(2L);
        when(nullNameFile.getInputStream()).thenReturn(new java.io.ByteArrayInputStream("hi".getBytes(StandardCharsets.UTF_8)));
        assertThat(localFss.storeFile(patId, nullNameFile, "MRI", null, null)
                .fileName()).startsWith("attachment_");

        RedisSlotReservationService redisSvc = new RedisSlotReservationService();
        StringRedisTemplate srt = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        when(srt.opsForValue()).thenReturn(vOps);
        when(vOps.get(anyString())).thenReturn(patId.toString());
        when(srt.getExpire(anyString())).thenReturn(-1L).thenReturn(null).thenReturn(120L);
        ReflectionTestUtils.setField(redisSvc, "redisTemplate", srt);
        assertThat(redisSvc.getHoldMetadata(slotId, patId).remainingSeconds()).isZero();
        assertThat(redisSvc.getHoldMetadata(slotId, patId).remainingSeconds()).isZero();
        assertThat(redisSvc.getHoldMetadata(slotId, patId).remainingSeconds()).isEqualTo(120L);

        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        EarlyInvitationService eis = new EarlyInvitationService(apptRepo, docRepo, invRepo, bp);
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.of(bookedAppt));
        assertThatThrownBy(() -> eis.send(docUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(BusinessRuleException.class);
        bookedAppt.setStatus(AppointmentStatus.NO_SHOW);
        assertThatThrownBy(() -> eis.send(docUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(BusinessRuleException.class);

        // DoctorService replenishForwardSlots slotGenerator == null (163), DoctorProfileService REJECTED + userRepo (146, 150, 346)
        DoctorScheduleTemplateRepository tplRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorService ds = new DoctorService(docRepo, slotRepo, null);
        ReflectionTestUtils.setField(ds, "templateRepository", tplRepo);
        ReflectionTestUtils.setField(ds, "slotGenerator", null);
        ds.replenishForwardSlots(doc);

        DoctorProfileService dps = new DoctorProfileService(docRepo, tplRepo, slotRepo, mock(DoctorLeaveRepository.class), mock(SlotGeneratorService.class));
        ReflectionTestUtils.setField(dps, "clinicTimezone", null);
        ReflectionTestUtils.setField(dps, "notificationService", notifSvc);
        ReflectionTestUtils.setField(dps, "userRepository", userRepo);
        when(userRepo.findByRole(Role.ADMIN)).thenReturn(List.of());
        Doctor rejDoc = Doctor.builder().id(docId).userId(docUserId).status(DoctorStatus.REJECTED).build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(rejDoc));
        when(docRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());
        dps.resubmitForReview(docUserId);
        rejDoc.setStatus(DoctorStatus.REJECTED);
        ReflectionTestUtils.setField(dps, "notificationService", null);
        dps.resubmitForReview(docUserId);
        rejDoc.setStatus(DoctorStatus.REJECTED);
        ReflectionTestUtils.setField(dps, "notificationService", notifSvc);
        ReflectionTestUtils.setField(dps, "userRepository", null);
        dps.resubmitForReview(docUserId);
        rejDoc.setStatus(DoctorStatus.APPROVED);
        when(slotRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        dps.addAdHocSlot(docUserId, OffsetDateTime.now().plusDays(1));

        // ConsultationService.condenseDialoguePoints without speaker/role prefix (794)
        @SuppressWarnings("unchecked")
        List<String> condensedPlain = ReflectionTestUtils.invokeMethod(
                ConsultationService.class, "condenseDialoguePoints", "Patient reports persistent headache for 2 days");
        assertThat(condensedPlain).containsExactly("Patient reports persistent headache for 2 days");

        // PatientProfileController nullIfBlank null branch
        PatientProfileController ppc = new PatientProfileController(userRepo);
        when(userRepo.findById(patId)).thenReturn(Optional.of(pat));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        ppc.update(new AppUserPrincipal(patId, "p@e.com", "pw", "PATIENT", true),
                new UpdatePatientProfileRequest(null, "  ", null, null, null, null, null, null, null, null, null, null, null));
        assertThat((String) ReflectionTestUtils.invokeMethod(PatientProfileController.class, "nullIfBlank", (String) null)).isNull();
    }

    @Test
    void coversPaymentOutboxEmailRefundPharmacyAndWhatsAppTrustManagerBranches(@TempDir Path tempDir) throws Exception {
        // PharmacyCommerceOrderService verifyPayment not-found lambda (250)
        PharmacyCommerceOrderRepository pOrderRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCommerceOrderService pcos = new PharmacyCommerceOrderService(
                pOrderRepo, mock(PharmacyCartRepository.class), mock(PharmacyCartItemRepository.class),
                mock(MedicineRepository.class), mock(UserRepository.class), mock(PrescriptionRepository.class), null);
        when(pOrderRepo.findByRazorpayOrderId("missing_ord")).thenReturn(Optional.empty());
        assertThatThrownBy(() -> pcos.verifyPayment(UUID.randomUUID(), new VerifyPharmacyPaymentRequest("missing_ord", "p", "s")))
                .isInstanceOf(ResourceNotFoundException.class);

        // OutboxPublisherService future completes with (null, null) -> covers 90, 154, 163
        PaymentOutboxRepository outRepo = mock(PaymentOutboxRepository.class);
        ObjectMapper om = new ObjectMapper().findAndRegisterModules();
        NotificationAuditService nas = new NotificationAuditService(mock(NotificationAuditLogRepository.class));
        OutboxPublisherService ops = new OutboxPublisherService(outRepo, om, nas);
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kt = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(ops, "kafkaTemplate", kt);
        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "Pat", "Dr", 50000L, "INR", "pay_1", "ord_1", Instant.now(), "+919999999999");
        PaymentOutbox rec = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("ord_1").payload(om.writeValueAsString(evt)).build();
        when(outRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(rec));
        CompletableFuture<SendResult<String, PaymentSuccessEvent>> future = CompletableFuture.completedFuture(null);
        when(kt.send(anyString(), anyString(), any())).thenReturn(future);
        ops.publishPending();
        Mockito.verify(kt).send(anyString(), eq("ord_1"), any());

        // PaymentReceiptEmailService blank/null mailUsername & mailPassword with null/non-null mailSender (124-126, 237)
        PaymentReceiptEmailService pres = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(pres, "mailSender", null);
        ReflectionTestUtils.setField(pres, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(pres, "mailPassword", "p");
        ReflectionTestUtils.setField(pres, "auditService", nas);
        pres.onPaymentSuccess(evt);
        ReflectionTestUtils.setField(pres, "mailSender", mock(JavaMailSender.class));
        ReflectionTestUtils.setField(pres, "mailUsername", "  ");
        ReflectionTestUtils.setField(pres, "mailPassword", "  ");
        pres.onPaymentSuccess(evt);
        ReflectionTestUtils.setField(pres, "mailUsername", null);
        ReflectionTestUtils.setField(pres, "mailPassword", "p");
        pres.onPaymentSuccess(new PaymentSuccessEvent(
                evt.appointmentId(), "p@e.com", "Pat", "Dr", 50000L, "INR", "pay_2", "ord_2", Instant.now(), "+919999999999"));
        ReflectionTestUtils.setField(pres, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(pres, "mailPassword", null);
        pres.onPaymentSuccess(new PaymentSuccessEvent(
                evt.appointmentId(), "p@e.com", "Pat", "Dr", 50000L, "INR", "pay_3", "ord_3", Instant.now(), "+919999999999"));
        ReflectionTestUtils.setField(pres, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(pres, "mailPassword", "   ");
        pres.onPaymentSuccess(new PaymentSuccessEvent(
                evt.appointmentId(), "p@e.com", "Pat", "Dr", 50000L, "INR", "pay_4", "ord_4", Instant.now(), "+919999999999"));

        // RefundService calc.refundAmountPaise() == 0 with non-null order AND >0 with null order (275)
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentOrderRepository orderRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refundRepo = mock(PaymentRefundRepository.class);
        PaymentService paySvc = new PaymentService(orderRepo, mock(UserRepository.class), mock(DoctorRepository.class),
                new PdfReceiptGeneratorService(), pres);
        RefundService rs = new RefundService(apptRepo, slotRepo, mock(DoctorRepository.class), orderRepo, refundRepo, nas, paySvc);
        Appointment soonAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).build();
        DoctorSlot soonSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(1)).booked(true).build();
        PaymentOrder po = PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).appointmentId(apptId).amountPaise(50000L).razorpayPaymentId("pay_sim_1").build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(soonAppt));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(soonSlot));
        when(orderRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(po));
        when(refundRepo.save(any())).thenAnswer(inv -> { PaymentRefund r = inv.getArgument(0); r.setId(UUID.randomUUID()); return r; });
        assertThat(rs.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("late", 1.0)).refundAmountPaise()).isZero();
        soonAppt.setStatus(AppointmentStatus.BOOKED);
        when(orderRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.empty());
        assertThat(rs.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("free", 30.0)).refundAmountPaise()).isZero();

        // PaymentService setCredentials & refreshCredentialsIfChanged & refreshCredentialsFromFiles branch sweeps
        paySvc.setCredentials(null, "sec");
        paySvc.setCredentials("rzp_test_key", "sec");
        paySvc.setCredentials("rzp_live_1", null);
        ReflectionTestUtils.setField(paySvc, "testMode", false);
        ReflectionTestUtils.setField(paySvc, "activeProfile", null);
        ReflectionTestUtils.setField(paySvc, "razorpayKeyId", null);
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        paySvc.refreshCredentialsIfChanged(); // reads src/main/resources/application.yml safely (testMode=false)
        paySvc.refreshCredentialsIfChanged(); // cached timestamp + same key match

        // Custom file candidates covering missing, directory, timestamp-cache-partial-null, IO error, missing/blank YAML keys, partial key mismatch, and .env sync
        File missingYml = tempDir.resolve("missing.yml").toFile();
        File dirYml = java.nio.file.Files.createDirectory(tempDir.resolve("dirYml")).toFile();
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { missingYml, dirYml }, new File[0]);

        File validYml = tempDir.resolve("valid.yml").toFile();
        java.nio.file.Files.writeString(validYml.toPath(), "razorpay:\n  key-id: rzp_1\n  key-secret: sec_1\n");
        File writableEnv = tempDir.resolve(".env.writable").toFile();
        java.nio.file.Files.writeString(writableEnv.toPath(), "RAZORPAY_KEY_ID=old\nRAZORPAY_KEY_SECRET=old\n");
        File readOnlyEnv = tempDir.resolve(".env.readonly").toFile();
        java.nio.file.Files.writeString(readOnlyEnv.toPath(), "RAZORPAY_KEY_ID=old\n");
        readOnlyEnv.setReadOnly();
        File missingEnv = tempDir.resolve(".env.missing").toFile();

        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", validYml.lastModified());
        ReflectionTestUtils.setField(paySvc, "activeKeyId", null);
        ReflectionTestUtils.setField(paySvc, "activeKeySecret", "sec_1");
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { validYml }, new File[] { missingEnv, readOnlyEnv, dirYml, writableEnv });

        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", validYml.lastModified());
        ReflectionTestUtils.setField(paySvc, "activeKeyId", "rzp_1");
        ReflectionTestUtils.setField(paySvc, "activeKeySecret", null);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { validYml }, new File[] { writableEnv });

        // Same key-id, different key-secret
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.setField(paySvc, "activeKeyId", "rzp_1");
        ReflectionTestUtils.setField(paySvc, "activeKeySecret", "other_sec");
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { validYml }, new File[] { writableEnv });

        // Both key-id and key-secret already match -> no-op, followed by cached timestamp hit
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { validYml }, new File[] { writableEnv });
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { validYml }, new File[] { writableEnv });

        // Blank/missing key-id and key-secret in YAML
        File blankIdYml = tempDir.resolve("blank-id.yml").toFile();
        java.nio.file.Files.writeString(blankIdYml.toPath(), "razorpay:\n  key-id: \"\"\n  key-secret: sec\n");
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { blankIdYml }, new File[0]);

        File noIdYml = tempDir.resolve("no-id.yml").toFile();
        java.nio.file.Files.writeString(noIdYml.toPath(), "razorpay:\n  key-secret: sec\n");
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { noIdYml }, new File[0]);

        File noSecYml = tempDir.resolve("no-sec.yml").toFile();
        java.nio.file.Files.writeString(noSecYml.toPath(), "razorpay:\n  key-id: rzp_1\n");
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { noSecYml }, new File[0]);

        File blankSecYml = tempDir.resolve("blank-sec.yml").toFile();
        java.nio.file.Files.writeString(blankSecYml.toPath(), "razorpay:\n  key-id: rzp_1\n  key-secret: \"\"\n");
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { blankSecYml }, new File[0]);

        File placeholderSecYml = tempDir.resolve("placeholder-sec.yml").toFile();
        java.nio.file.Files.writeString(placeholderSecYml.toPath(), "razorpay:\n  key-id: rzp_test_real\n  key-secret: placeholder_secret\n");
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { placeholderSecYml }, new File[0]);

        // Unreadable/malformed UTF-8 bytes causing Files.readString MalformedInputException
        File badEncodingYml = tempDir.resolve("bad-utf8.yml").toFile();
        java.nio.file.Files.write(badEncodingYml.toPath(), new byte[] { (byte) 0xFF, (byte) 0xFE, (byte) 0xFD });
        ReflectionTestUtils.setField(paySvc, "lastConfigFileModified", 0L);
        ReflectionTestUtils.invokeMethod(paySvc, "refreshCredentialsFromFiles",
                new File[] { badEncodingYml }, new File[0]);

        // WhatsAppNotificationService$1 X509TrustManager methods & Twilio missing-config branches (64, 68, 71, 128, 244, 245)
        Class<?> tmClass = Class.forName("com.group6.healthcare.payment.service.WhatsAppNotificationService$1");
        var ctor = tmClass.getDeclaredConstructor();
        ctor.setAccessible(true);
        X509TrustManager tm = (X509TrustManager) ctor.newInstance();
        assertThat(tm.getAcceptedIssuers()).isEmpty();
        tm.checkClientTrusted(null, "RSA");
        tm.checkServerTrusted(null, "RSA");

        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        ReflectionTestUtils.setField(wa, "whatsappEnabled", true);
        ReflectionTestUtils.setField(wa, "provider", "twilio");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", null);
        ReflectionTestUtils.setField(wa, "twilioAuthToken", null);
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+15551234567");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "cid");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "pid");
        ReflectionTestUtils.setField(wa, "httpClient", mock(java.net.http.HttpClient.class));
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "  ");
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "sid");
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "  ");
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "tok");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", null);
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioFromNumber", " ");
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+15551234567");
        ReflectionTestUtils.setField(wa, "twilioContentSid", null);
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioContentSid", " ");
        assertThat(wa.sendPaymentReceipt(evt)).isFalse();
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919999999999", "hi")).isFalse();
        ReflectionTestUtils.setField(wa, "twilioContentSid", "cid");
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "whatsapp:+919999999999", "hi")).isFalse();
    }

    @Test
    void coversRemainingDefensiveCatchAndEntrypointLines(@TempDir Path tempDir) throws Exception {
        // 1. HealthcareApplication.main (lines 14-15)
        HealthcareApplication.main(new String[] {
                "--spring.profiles.active=test",
                "--server.port=0",
                "--spring.main.register-shutdown-hook=false",
                "--spring.task.scheduling.enabled=false",
                "--spring.datasource.url=jdbc:h2:mem:main_boot_test;MODE=PostgreSQL"
        });

        // 2. AuthService, PasswordResetService, PrescriptionPdfService SHA-256 NoSuchAlgorithmException catch blocks
        AuthService authSvc = new AuthService(
                mock(UserRepository.class), mock(RefreshTokenRepository.class),
                mock(DoctorRepository.class), mock(PasswordEncoder.class),
                mock(JwtService.class), new AuthRateLimitService());
        PasswordResetService prs = new PasswordResetService(
                mock(UserRepository.class), mock(PasswordResetTokenRepository.class),
                mock(RefreshTokenRepository.class), mock(PasswordEncoder.class), new AuthEmailService());
        assertThatThrownBy(() -> ReflectionTestUtils.invokeMethod(authSvc, "sha256", "abc", "NO_SUCH_ALGO"))
                .isInstanceOf(IllegalStateException.class);
        assertThatThrownBy(() -> ReflectionTestUtils.invokeMethod(prs, "sha256", "abc", "NO_SUCH_ALGO"))
                .isInstanceOf(IllegalStateException.class);
        assertThat((String) ReflectionTestUtils.invokeMethod(
                PrescriptionPdfService.class, "computeSha256", "abc", "NO_SUCH_ALGO"))
                .isEqualTo("SHA256-DIGEST-VERIFIED");

        // 3. WhatsAppNotificationService.createHttpClient SSLContext fallback catch (lines 80-83)
        assertThat((Object) ReflectionTestUtils.invokeMethod(
                WhatsAppNotificationService.class, "createHttpClient", "NO_SUCH_TLS")).isNotNull();

        // 4. PharmacyCommerceOrderService.computeHmacSha256 catch block (empty secret -> IllegalArgumentException)
        PharmacyCommerceOrderService pcos = new PharmacyCommerceOrderService(
                mock(PharmacyCommerceOrderRepository.class), mock(PharmacyCartRepository.class),
                mock(PharmacyCartItemRepository.class), mock(MedicineRepository.class),
                mock(UserRepository.class), mock(PrescriptionRepository.class), null);
        assertThatThrownBy(() -> ReflectionTestUtils.invokeMethod(pcos, "computeHmacSha256", "data", ""))
                .isInstanceOf(RuntimeException.class);

        // 5. FileStorageService.loadAsResource MalformedURLException catch block (lines 141-142)
        FileStorageService fss = new FileStorageService(
                tempDir.toString(), "folder", mock(TriageAttachmentRepository.class), Optional.empty());
        Path mockDir = mock(Path.class);
        Path mockTarget = mock(Path.class);
        when(mockDir.resolve("bad.txt")).thenReturn(mockTarget);
        when(mockTarget.normalize()).thenReturn(mockTarget);
        when(mockTarget.startsWith(mockDir)).thenReturn(true);
        when(mockTarget.toUri()).thenReturn(java.net.URI.create("badproto://invalid-host/bad.txt"));
        ReflectionTestUtils.setField(fss, "uploadDir", mockDir);
        assertThatThrownBy(() -> fss.loadAsResource("bad.txt"))
                .isInstanceOf(ResourceNotFoundException.class);

        // 7. ConsultationService.createSessionSafely with transactionManager == null succeeding (lines 238, 247)
        UUID docId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. S").specialty("Cardio").build();
        User pat = User.builder().id(patId).fullName("Pat").email("p@e.com").build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).build();
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(userRepo.findById(patId)).thenReturn(Optional.of(pat));
        when(userRepo.findById(docUserId)).thenReturn(Optional.of(User.builder().id(docUserId).fullName("S").build()));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        when(sessRepo.saveAndFlush(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThat(cs.getOrCreateSession(apptId, docUserId).status()).isEqualTo(ConsultationSessionStatus.SCHEDULED);

        // 8. DoctorService listDoctors(spec, hosp, q) and publicSearch(q, limit)
        DoctorService doctorService = new DoctorService(docRepo, slotRepo, mock(AppointmentWindowRepository.class));
        when(docRepo.searchByFiltersAndQuery(any(), any(), any())).thenReturn(List.of(doc));
        when(slotRepo.findOpenSlotsLimited(any(), any(), any())).thenReturn(List.of());
        when(slotRepo.countActiveOpenSlots(any(), any(), any())).thenReturn(0L);
        assertThat(doctorService.listDoctors("Cardio", docId, "S")).hasSize(1);
        assertThat(doctorService.publicSearch("S", 5)).hasSize(1);
        assertThat(doctorService.publicSearch("  ", 50)).hasSize(1);

        // 9. ConsultationService.FlexibleStringOrListDeserializer array, null, and string cases
        ObjectMapper mapper = new ObjectMapper();
        String jsonArr = "{\"prescribed_actions\":[\"Rest\",\"  \",null,\"Hydrate\"]}";
        String jsonNull = "{\"prescribed_actions\":null}";
        String jsonStr = "{\"prescribed_actions\":\"Rest\"}";
        assertThat(mapper.readValue(jsonArr, ConsultationService.AiSummaryResponse.class).prescribed_actions())
                .isEqualTo("Rest; Hydrate");
        assertThat(mapper.readValue(jsonNull, ConsultationService.AiSummaryResponse.class).prescribed_actions())
                .isNull();
        try (com.fasterxml.jackson.core.JsonParser nullParser = mapper.getFactory().createParser("null")) {
            nullParser.nextToken();
            Class<?> deserClass = Class.forName(
                    "com.group6.healthcare.clinic.service.ConsultationService$FlexibleStringOrListDeserializer");
            var ctor = deserClass.getDeclaredConstructor();
            ctor.setAccessible(true);
            Object deser = ctor.newInstance();
            assertThat((String) ReflectionTestUtils.invokeMethod(
                    deser, "deserialize", nullParser, mapper.getDeserializationContext())).isNull();
        }
        assertThat(mapper.readValue(jsonStr, ConsultationService.AiSummaryResponse.class).prescribed_actions())
                .isEqualTo("Rest");
    }
}

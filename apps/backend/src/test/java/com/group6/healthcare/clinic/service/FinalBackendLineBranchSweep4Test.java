package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.controller.FileController;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.CreateReviewRequest;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.dto.ScheduleTemplateDto;
import com.group6.healthcare.clinic.dto.UpdateDoctorProfileRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorReview;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.MealTiming;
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
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorReviewRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.repository.PharmacyOrderRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.QueueAuditEventRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.clinic.seed.ClinicSeedRunner;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.group6.healthcare.user.service.ComplianceService;
import jakarta.mail.internet.MimeMessage;
import jakarta.persistence.EntityManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.Pageable;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.http.MediaType;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.JavaMailSenderImpl;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.io.StringWriter;
import java.math.BigDecimal;
import java.nio.file.Path;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyDouble;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class FinalBackendLineBranchSweep4Test {

    @Test
    void appointmentAndConsultationAllRemainingBranches() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID otherPatId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID otherDocId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID otherDocSlotId = UUID.randomUUID();
        UUID bookedSlotId = UUID.randomUUID();
        UUID pastSlotId = UUID.randomUUID();
        UUID goodSlot2Id = UUID.randomUUID();
        UUID winId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        FileStorageService fsSvc = mock(FileStorageService.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        RedisSlotReservationService redisHold = mock(RedisSlotReservationService.class);
        UserNotificationService notifSvc = mock(UserNotificationService.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);

        AppointmentService svc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsSvc);
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. Strange").specialty("Neuro").build();
        Doctor docNullUser = Doctor.builder().id(otherDocId).userId(null).fullName("Alice").specialty(null).build();
        DoctorSlot openSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(4)).booked(false).build();
        DoctorSlot otherDocSlot = DoctorSlot.builder().id(otherDocSlotId).doctorId(otherDocId).slotAt(OffsetDateTime.now().plusHours(5)).booked(false).build();
        DoctorSlot bookedSlot = DoctorSlot.builder().id(bookedSlotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(6)).booked(true).build();
        DoctorSlot pastSlot = DoctorSlot.builder().id(pastSlotId).doctorId(docId).slotAt(OffsetDateTime.now().minusHours(2)).booked(false).build();
        DoctorSlot goodSlot2 = DoctorSlot.builder().id(goodSlot2Id).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(8)).booked(false).build();

        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findById(otherDocId)).thenReturn(Optional.of(docNullUser));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(otherPatId)).thenReturn(Optional.empty());
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(openSlot));
        when(slotRepo.findForUpdate(otherDocSlotId)).thenReturn(Optional.of(otherDocSlot));
        when(slotRepo.findForUpdate(bookedSlotId)).thenReturn(Optional.of(bookedSlot));
        when(slotRepo.findForUpdate(pastSlotId)).thenReturn(Optional.of(pastSlot));
        when(slotRepo.findForUpdate(goodSlot2Id)).thenReturn(Optional.of(goodSlot2));
        when(apptRepo.save(any())).thenAnswer(inv -> {
            Appointment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(apptId);
            return a;
        });

        // 1. book with null props/windowRepo/paymentRepo/redis/notifications & valid assessment & empty attachments
        UUID assessId = UUID.randomUUID();
        when(triageRepo.findById(assessId)).thenReturn(Optional.of(
                TriageAssessment.builder().id(assessId).patientId(patId).urgency(Urgency.URGENT).chiefComplaint("Headache").build()));
        assertThat(svc.book(docId == null ? null : patId, new BookAppointmentRequest(
                otherDocId, otherDocSlotId, assessId, ConsultationType.IN_PERSON, List.of(), UUID.randomUUID())).urgency())
                .isEqualTo(Urgency.URGENT);

        // Wrong doctor slot, Redis hold conflict on book, wrong-patient assessment
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, otherDocSlotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        ReflectionTestUtils.setField(svc, "redisSlotReservationService", redisHold);
        when(redisHold.isSlotAvailableForPatient(slotId, patId)).thenReturn(false);
        when(redisHold.getHoldMetadata(slotId, patId)).thenReturn(new RedisSlotReservationService.HoldMetadata(true, false, 120L));
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(ConflictException.class);

        when(redisHold.isSlotAvailableForPatient(slotId, patId)).thenReturn(true);
        when(redisHold.isSlotAvailableForPatient(slotId, otherPatId)).thenReturn(true);
        assertThatThrownBy(() -> svc.book(otherPatId, new BookAppointmentRequest(docId, slotId, assessId, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        // Payment gate combinations
        BookingProperties props = new BookingProperties();
        props.setRequirePaidOrder(true);
        ReflectionTestUtils.setField(svc, "bookingProperties", props);
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        ReflectionTestUtils.setField(svc, "paymentOrderRepository", poRepo);
        ReflectionTestUtils.setField(svc, "notificationService", notifSvc);
        UUID poId = UUID.randomUUID();
        PaymentOrder unpaid = PaymentOrder.builder().id(poId).patientId(patId).status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(unpaid));
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, poId)))
                .isInstanceOf(BusinessRuleException.class);
        PaymentOrder wrongUserPo = PaymentOrder.builder().id(poId).patientId(otherPatId).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(wrongUserPo));
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, poId)))
                .isInstanceOf(BusinessRuleException.class);
        PaymentOrder alreadyLinked = PaymentOrder.builder().id(poId).patientId(null).appointmentId(apptId).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(alreadyLinked));
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, poId)))
                .isInstanceOf(ConflictException.class);
        PaymentOrder validPo = PaymentOrder.builder().id(poId).patientId(null).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findById(poId)).thenReturn(Optional.of(validPo));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").build()));
        assertThat(svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.IN_PERSON, null, poId)).status())
                .isEqualTo(AppointmentStatus.BOOKED);

        // releaseWindowSeat edge variants
        ReflectionTestUtils.setField(svc, "appointmentWindowRepository", winRepo);
        AppointmentWindow notFullZero = AppointmentWindow.builder().id(winId).bookedCount(0).capacity(6).status(AppointmentWindowStatus.OPEN).build();
        when(winRepo.findForUpdate(winId)).thenReturn(Optional.of(notFullZero));
        ReflectionTestUtils.invokeMethod(svc, "releaseWindowSeat", Appointment.builder().appointmentWindowId(winId).build());
        AppointmentWindow fullStillFull = AppointmentWindow.builder().id(winId).bookedCount(7).capacity(6).status(AppointmentWindowStatus.FULL).build();
        when(winRepo.findForUpdate(winId)).thenReturn(Optional.of(fullStillFull));
        ReflectionTestUtils.invokeMethod(svc, "releaseWindowSeat", Appointment.builder().appointmentWindowId(winId).build());

        // listForDoctor empty/PAST/ALL & doctorAction edge guards
        assertThat(svc.listForDoctor(otherPatId, AppointmentService.DoctorQueueScope.ACTIVE)).isEmpty();
        when(apptRepo.findByDoctorIdAndStatusInOrderByCreatedAtDesc(eq(docId), any())).thenReturn(List.of());
        assertThat(svc.listForDoctor(docUserId, AppointmentService.DoctorQueueScope.PAST)).isEmpty();
        assertThat(svc.listForDoctor(docUserId, AppointmentService.DoctorQueueScope.ALL)).isEmpty();

        Appointment booked = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.BOOKED).urgency(Urgency.ROUTINE).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(booked));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(openSlot));
        ReflectionTestUtils.setField(svc, "consultationSessionRepository", sessRepo);

        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.ACCEPT, null, null, "Welcome"));
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "  "));
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId,
                new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        booked.setStatus(AppointmentStatus.CONFIRMED);
        booked.setConsultationType(ConsultationType.VIDEO);
        ConsultationSession doneSess = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .status(ConsultationSessionStatus.COMPLETED).summaryChiefComplaint("x").summaryDoctorAdvice("y").endedAt(OffsetDateTime.now()).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(doneSess));
        doc.setFullName("Alice");
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null));
        doc.setFullName(null);
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null));

        booked.setStatus(AppointmentStatus.NO_SHOW);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        booked.setStatus(AppointmentStatus.EXPIRED);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        // OVERRIDE_URGENCY with null fullName + cancel illegal states
        booked.setStatus(AppointmentStatus.BOOKED);
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.EMERGENCY, "acute", null));
        for (AppointmentStatus badSt : List.of(AppointmentStatus.CANCELLED, AppointmentStatus.COMPLETED, AppointmentStatus.NO_SHOW, AppointmentStatus.EXPIRED)) {
            booked.setStatus(badSt);
            assertThatThrownBy(() -> svc.cancel(patId, apptId)).isInstanceOf(BusinessRuleException.class);
        }

        // reschedule error matrix + null redis
        assertThatThrownBy(() -> svc.reschedule(otherPatId, apptId, goodSlot2Id)).isInstanceOf(BusinessRuleException.class);
        booked.setStatus(AppointmentStatus.CANCELLED);
        assertThatThrownBy(() -> svc.reschedule(patId, apptId, goodSlot2Id)).isInstanceOf(BusinessRuleException.class);
        booked.setStatus(AppointmentStatus.CONFIRMED);
        booked.setSlotId(pastSlotId);
        assertThatThrownBy(() -> svc.reschedule(patId, apptId, goodSlot2Id)).isInstanceOf(BusinessRuleException.class);
        booked.setSlotId(slotId);
        assertThatThrownBy(() -> svc.reschedule(patId, apptId, otherDocSlotId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.reschedule(patId, apptId, bookedSlotId)).isInstanceOf(ConflictException.class);
        assertThatThrownBy(() -> svc.reschedule(patId, apptId, pastSlotId)).isInstanceOf(BusinessRuleException.class);
        ReflectionTestUtils.setField(svc, "redisSlotReservationService", null);
        booked.setNotes(null);
        assertThat(svc.reschedule(patId, apptId, goodSlot2Id).rescheduleCount()).isEqualTo(1);

        // bookFollowUp error matrix
        assertThatThrownBy(() -> svc.bookFollowUp(otherPatId, apptId, slotId, ConsultationType.IN_PERSON)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.bookFollowUp(patId, apptId, slotId, ConsultationType.IN_PERSON)).isInstanceOf(BusinessRuleException.class);
        booked.setStatus(AppointmentStatus.COMPLETED);
        booked.setChiefComplaint("Fever");
        assertThatThrownBy(() -> svc.bookFollowUp(patId, apptId, otherDocSlotId, ConsultationType.IN_PERSON)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> svc.bookFollowUp(patId, apptId, bookedSlotId, ConsultationType.IN_PERSON)).isInstanceOf(ConflictException.class);
        assertThatThrownBy(() -> svc.bookFollowUp(patId, apptId, pastSlotId, ConsultationType.IN_PERSON)).isInstanceOf(BusinessRuleException.class);
        ReflectionTestUtils.setField(svc, "redisSlotReservationService", redisHold);
        when(redisHold.isSlotAvailableForPatient(slotId, patId)).thenReturn(false);
        assertThatThrownBy(() -> svc.bookFollowUp(patId, apptId, slotId, ConsultationType.IN_PERSON)).isInstanceOf(ConflictException.class);
        when(redisHold.isSlotAvailableForPatient(slotId, patId)).thenReturn(true);
        openSlot.setBooked(false);
        assertThat(svc.bookFollowUp(patId, apptId, slotId, ConsultationType.VIDEO).chiefComplaint()).startsWith("Follow-up");

        // get + hydrate auto-expire & toResponse nulls
        booked.setSlotId(pastSlotId);
        booked.setStatus(AppointmentStatus.CONFIRMED);
        when(slotRepo.findById(pastSlotId)).thenReturn(Optional.of(pastSlot));
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        when(userRepo.findById(patId)).thenReturn(Optional.empty());
        when(slotRepo.findById(pastSlotId)).thenReturn(Optional.empty());
        ReflectionTestUtils.setField(svc, "earlyConsultationInvitationRepository", invRepo);
        booked.setEarlyInvitationStatus(EarlyInvitationStatus.PENDING);
        when(invRepo.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        assertThat(svc.get(apptId, null).doctorName()).isNull();

        Appointment pastBooked = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(pastSlotId)
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.BOOKED).urgency(Urgency.ROUTINE).build();
        Appointment pastConf = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(pastSlotId)
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.CONFIRMED).urgency(Urgency.ROUTINE).build();
        Appointment missingSlotAppt = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(UUID.randomUUID())
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.CONFIRMED).urgency(Urgency.ROUTINE)
                .checkInOpenAt(OffsetDateTime.now().minusMinutes(5)).build();
        when(slotRepo.findAllById(any())).thenReturn(List.of(pastSlot));
        when(docRepo.findAllById(any())).thenReturn(List.of());
        when(userRepo.findAllById(any())).thenReturn(List.of());
        assertThat(svc.hydrateList(List.of(pastBooked, pastConf, missingSlotAppt))).hasSize(3);

        // ConsultationService remaining branches
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        when(docRepo.findById(docId)).thenReturn(Optional.of(docNullUser)); // doctor.getUserId == null branch
        Appointment videoConf = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(goodSlot2Id)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoConf));
        when(slotRepo.findById(goodSlot2Id)).thenReturn(Optional.of(goodSlot2));
        ConsultationSession waitSess = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .roomId("pc-1").status(ConsultationSessionStatus.SCHEDULED).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(waitSess));
        assertThat(cs.getOrCreateSession(apptId, patId).canJoin()).isFalse(); // future slot > 15m -> unlock msg

        videoConf.setStatus(AppointmentStatus.BOOKED);
        assertThat(cs.getOrCreateSession(apptId, patId).joinMessage()).contains("Waiting for clinician confirmation");
        goodSlot2.setSlotAt(OffsetDateTime.now().plusMinutes(5));
        assertThat(cs.getOrCreateSession(apptId, patId).joinMessage()).contains("Waiting for clinician confirmation");

        doc.setUserId(docUserId);
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        assertThatThrownBy(() -> cs.getOrCreateSession(apptId, null)).isInstanceOf(BusinessRuleException.class);
        videoConf.setStatus(AppointmentStatus.EXPIRED);
        assertThatThrownBy(() -> cs.getOrCreateSession(apptId, patId)).isInstanceOf(BusinessRuleException.class);
        videoConf.setStatus(AppointmentStatus.NO_SHOW);
        assertThatThrownBy(() -> cs.getOrCreateSession(apptId, patId)).isInstanceOf(BusinessRuleException.class);
        videoConf.setStatus(AppointmentStatus.CANCELLED);
        assertThatThrownBy(() -> cs.getOrCreateSession(apptId, patId)).isInstanceOf(BusinessRuleException.class);

        // Redis dialogue & signaling success + empty/skip branches
        videoConf.setStatus(AppointmentStatus.CONFIRMED);
        StringRedisTemplate rtOk = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ZSetOperations<String, String> zOk = mock(ZSetOperations.class);
        when(rtOk.opsForZSet()).thenReturn(zOk);
        ReflectionTestUtils.setField(cs, "redisTemplate", rtOk);
        when(zOk.rangeByScore(anyString(), anyDouble(), anyDouble())).thenReturn(Set.of(
                "{\"type\":\"CHAT\",\"senderId\":\"" + docUserId + "\",\"senderRole\":\"DOCTOR\",\"payload\":\"hello\",\"timestamp\":50}",
                "{\"type\":\"CHAT\",\"senderId\":\"" + patId + "\",\"senderRole\":\"PATIENT\",\"payload\":\"ok\",\"timestamp\":5}"));
        assertThat(cs.pollSignals(apptId, docUserId, 10L)).isEmpty();

        ReflectionTestUtils.invokeMethod(cs, "appendDialogueMessage", apptId,
                new ConsultationSignalMessage("CHAT", patId, "PATIENT", "{\"text\":\"   \"}", 10L));
        when(zOk.rangeByScore(anyString(), eq(0.0), eq(Double.POSITIVE_INFINITY)))
                .thenReturn(Set.of("{\"type\":\"TRANSCRIPT_CHUNK\",\"senderId\":\"" + patId + "\",\"senderRole\":\"PATIENT\",\"payload\":\"{\\\"text\\\":\\\"hello doctor\\\"}\",\"timestamp\":20}"));
        assertThat(cs.getDialogueHistory(apptId, patId)).hasSize(1);

        // endConsultation with blank aiServiceUrl + condensed_transcript AI branch
        ReflectionTestUtils.setField(cs, "aiServiceUrl", "");
        videoConf.setChiefComplaint("  ");
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        waitSess.setStatus(ConsultationSessionStatus.IN_PROGRESS);
        assertThat(cs.endConsultation(apptId, docUserId, null).summaryChiefComplaint()).isNotNull();

        RestClient.Builder csRc = RestClient.builder();
        MockRestServiceServer csSrv = MockRestServiceServer.bindTo(csRc).build();
        ReflectionTestUtils.setField(cs, "restClient", csRc.build());
        ReflectionTestUtils.setField(cs, "aiServiceUrl", "http://cs-ai/");
        csSrv.expect(requestTo("http://cs-ai/summarize-consultation")).andRespond(withSuccess(
                "{\"chief_complaint\":\"C\",\"communication_summary\":\"\",\"observations\":\"O\",\"doctor_advice\":\"A\",\"prescribed_actions\":\"P\",\"follow_up\":\"F\",\"safety_disclaimer\":\"D\",\"condensed_transcript\":\"Condensed!\",\"key_points\":[]}",
                MediaType.APPLICATION_JSON));
        videoConf.setStatus(AppointmentStatus.CONFIRMED);
        waitSess.setStatus(ConsultationSessionStatus.WAITING);
        assertThat(cs.endConsultation(apptId, docUserId, new ConsultationEndRequest("tr", "dn", "ob", "act", "fu"))
                .summaryCommunication()).isEqualTo("Condensed!");
        csSrv.verify();

        // condenseDialoguePoints edge coverage
        assertThat((List<?>) ReflectionTestUtils.invokeMethod(ConsultationService.class, "condenseDialoguePoints", "")).isEmpty();
        @SuppressWarnings("unchecked")
        List<String> freeLines = (List<String>) ReflectionTestUtils.invokeMethod(
                ConsultationService.class, "condenseDialoguePoints", "hello\n...\nFree text line");
        assertThat(freeLines).containsExactly("Free text line");
        String det = ReflectionTestUtils.invokeMethod(ConsultationService.class, "buildDeterministicCommunicationSummary",
                "Pat", "Dr", "Headache", "", "", "", "", "hello");
        assertThat(det).doesNotContain("Key Takeaways");
    }

    @Test
    void historyPrescriptionPdfDoctorsQueueAdminSeedAndFilesBranches(@TempDir Path tempDir) throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);

        // 1. PatientHistorySummaryService empty prior visits + blank aiServiceUrl + all deterministic flags
        PatientHistorySummaryService phs = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, triageRepo, sessRepo, rxRepo, itemRepo, new ObjectMapper());
        ReflectionTestUtils.setField(phs, "aiServiceUrl", " ");
        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. N").specialty(null).hospital("H").build();
        Appointment cur = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).consultationType(null).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(cur));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").gender("MALE")
                .allergies("Penicillin").conditions("Asthma").build()));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(cur));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        assertThat(phs.getPreVisitSummary(docUserId, apptId).plainLanguageSummary()).contains("no prior visits recorded");

        // AI returning blank summary / null disclaimer & prior visit missing slotAt & null ConsultationType/Status
        Appointment prev1 = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId).slotId(slotId)
                .status(null).consultationType(null).chiefComplaint("").createdAt(OffsetDateTime.now().minusDays(2)).build();
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(cur, prev1));
        when(docRepo.findAllById(any())).thenReturn(List.of());
        when(slotRepo.findAllById(any())).thenReturn(List.of(DoctorSlot.builder().id(slotId).slotAt(null).build()));
        when(sessRepo.findByAppointmentIdIn(any())).thenReturn(List.of(ConsultationSession.builder().appointmentId(prev1.getId()).summaryDoctorAdvice(" ").build()));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                TriageAssessment.builder().id(UUID.randomUUID()).patientId(patId).chiefComplaint("Pain").symptomsJson("[\"fever\"]")
                        .durationDays(2).painLevel(8).fever(true).chestPain(true).shortnessOfBreath(true).urgency(Urgency.EMERGENCY).rationale("red").createdAt(OffsetDateTime.now()).build()));
        RestClient.Builder phsRc = RestClient.builder();
        MockRestServiceServer phsSrv = MockRestServiceServer.bindTo(phsRc).build();
        ReflectionTestUtils.setField(phs, "aiServiceUrl", "http://phs-ai");
        ReflectionTestUtils.setField(phs, "restClient", phsRc.build());
        phsSrv.expect(requestTo("http://phs-ai/summarize-patient-history")).andRespond(withSuccess(
                "{\"plain_language_summary\":\"   \",\"key_highlights\":null,\"ai_powered\":null,\"disclaimer\":null}", MediaType.APPLICATION_JSON));
        assertThat(phs.getPreVisitSummary(docUserId, apptId).aiPowered()).isFalse();
        phsSrv.verify();

        // 2. PrescriptionPdfService catch 389-390 + full null/optional variants
        PrescriptionPdfService pdfSvc = new PrescriptionPdfService();
        assertThatThrownBy(() -> pdfSvc.render(null)).isInstanceOf(RuntimeException.class);
        assertThat(pdfSvc.render(new PrescriptionResponse(
                null, null, null, null, null, null, null, null, "",
                PrescriptionStatus.SIGNED, OffsetDateTime.now(), null, null, "", 0, "",
                List.of(new PrescriptionItemDto(null, "DrugA", null, null, null, "", List.of())), null, null))).isNotEmpty();
        assertThat(pdfSvc.render(new PrescriptionResponse(
                UUID.randomUUID(), apptId, patId, "Pat", docId, "Doc", "Med", "Hosp", "REG",
                PrescriptionStatus.VOIDED, null, null, null, "Note", 5, "   ",
                null, OffsetDateTime.now(), OffsetDateTime.now()))).isNotEmpty();

        // 3. PrescriptionService + PrescriptionItem entity branches
        PrescriptionRepository rxRepo2 = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo2 = mock(PrescriptionItemRepository.class);
        PrescriptionService rxSvc = new PrescriptionService(rxRepo2, itemRepo2, apptRepo, docRepo, userRepo);
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        UUID rxId = UUID.randomUUID();
        Prescription draft = Prescription.builder().id(rxId).appointmentId(apptId).patientId(patId).doctorId(docId).status(PrescriptionStatus.DRAFT).build();
        when(rxRepo2.findById(rxId)).thenReturn(Optional.of(draft));
        assertThatThrownBy(() -> rxSvc.get(rxId, UUID.randomUUID(), null)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> rxSvc.get(rxId, patId, null)).isInstanceOf(ResourceNotFoundException.class);
        when(docRepo.findByUserId(UUID.randomUUID())).thenReturn(Optional.of(Doctor.builder().id(UUID.randomUUID()).build()));
        UUID otherDocUser = UUID.randomUUID();
        when(docRepo.findByUserId(otherDocUser)).thenReturn(Optional.of(Doctor.builder().id(UUID.randomUUID()).build()));
        assertThatThrownBy(() -> rxSvc.get(rxId, null, otherDocUser)).isInstanceOf(BusinessRuleException.class);
        when(rxRepo2.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(draft));
        assertThat(rxSvc.listForPatient(patId)).isEmpty();
        assertThatThrownBy(() -> rxSvc.listForAppointment(apptId, UUID.randomUUID(), null)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> rxSvc.listForAppointment(apptId, null, otherDocUser)).isInstanceOf(BusinessRuleException.class);
        when(rxRepo2.findByAppointmentIdOrderByCreatedAtAsc(apptId)).thenReturn(List.of(draft));
        assertThat(rxSvc.listForAppointment(apptId, patId, null)).isEmpty();
        assertThat(rxSvc.listForAppointment(apptId, null, docUserId)).hasSize(1);

        PrescriptionItem pItem = PrescriptionItem.builder().mealTimingCsv("  ").createdAt(OffsetDateTime.now()).build();
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.UNSPECIFIED);
        ReflectionTestUtils.invokeMethod(pItem, "onCreate");
        pItem.setMealTimingCsv("UNKNOWN_X");
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.UNSPECIFIED);
        pItem.setMealTimingList(null);
        assertThat(pItem.getMealTimingCsv()).isEqualTo("UNSPECIFIED");
        pItem.setMealTimingList(List.of(MealTiming.BEFORE_BREAKFAST, MealTiming.AFTER_DINNER));
        assertThat(pItem.getMealTimingCsv()).isEqualTo("BEFORE_BREAKFAST,AFTER_DINNER");

        // 4. DoctorProfileService, DoctorService, DoctorReviewService, EarlyInvitationService, QueueManagerService
        DoctorScheduleTemplateRepository tplRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorLeaveRepository leaveRepo = mock(DoctorLeaveRepository.class);
        SlotGeneratorService slotGen = new SlotGeneratorService(tplRepo, slotRepo, leaveRepo);
        DoctorProfileService dps = new DoctorProfileService(docRepo, tplRepo, slotRepo, leaveRepo, slotGen);
        doc.setStatus(DoctorStatus.APPROVED);
        assertThat(dps.updateMyProfile(docUserId, new UpdateDoctorProfileRequest(
                "Dr. N", "Cardio", "H2", UUID.randomUUID(), "R1", 10, BigDecimal.TEN, "EN", "Bio", "img")).fullName()).isEqualTo("Dr. N");
        assertThat(dps.updateMyProfile(docUserId, new UpdateDoctorProfileRequest(
                null, null, null, null, null, null, null, null, null, null)).reviewCount()).isEqualTo(0);

        UUID openSlotId = UUID.randomUUID();
        when(slotRepo.findById(openSlotId)).thenReturn(Optional.of(DoctorSlot.builder().id(openSlotId).doctorId(docId).booked(false).build()));
        dps.deleteSlot(docUserId, openSlotId); // redis null branch
        ReflectionTestUtils.setField(dps, "appointmentRepository", null);
        when(leaveRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(leaveRepo.findOverlappingLeaves(any(), any(), any())).thenReturn(List.of());
        dps.createLeave(docUserId, new com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest(LocalDate.now().plusDays(1), LocalDate.now().plusDays(1), null));

        DoctorService ds = new DoctorService(docRepo, slotRepo, mock(AppointmentWindowRepository.class));
        DoctorSlot previewSlot = DoctorSlot.builder().id(openSlotId).doctorId(docId).slotAt(OffsetDateTime.now().plusDays(1)).build();
        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of(doc));
        when(slotRepo.findActiveSlotsBetween(any(), any(), any())).thenReturn(List.of(previewSlot));
        when(slotRepo.findOpenSlots(any(), any())).thenReturn(List.of());
        when(slotRepo.findOpenSlotsLimited(any(), any(), any())).thenReturn(List.of(previewSlot));
        assertThat(ds.listDoctors(null, null)).hasSize(1);
        assertThat(ds.listOpenSlots(docId)).hasSize(1);
        ReflectionTestUtils.setField(ds, "templateRepository", tplRepo);
        ReflectionTestUtils.setField(ds, "slotGenerator", slotGen);
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of(
                DoctorScheduleTemplate.builder().doctorId(docId).dayOfWeek(1).startTime(LocalTime.of(9, 0)).endTime(LocalTime.of(10, 0)).slotDurationMinutes(30).build()));
        ds.replenishAllApprovedDoctors();

        DoctorReviewRepository revRepo = mock(DoctorReviewRepository.class);
        DoctorReviewService drs = new DoctorReviewService(revRepo, apptRepo, docRepo, userRepo);
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(Appointment.builder().id(apptId).patientId(patId).doctorId(docId).status(AppointmentStatus.COMPLETED).build()));
        when(revRepo.existsByAppointmentId(apptId)).thenReturn(false);
        when(revRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThat(drs.createReview(patId, apptId, new CreateReviewRequest(5, "Great", "kind", true)).patientName()).isEqualTo("Verified Patient");
        when(docRepo.findAllById(any())).thenReturn(List.of());
        when(revRepo.findFeaturedReviews(any())).thenReturn(List.of(DoctorReview.builder().doctorId(docId).rating(5).isAnonymous(false).patientName("P").build()));
        assertThat(drs.getFeaturedReviewsForLanding(0)).hasSize(1);
        when(revRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(DoctorReview.builder().doctorId(docId).build()));
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThat(drs.getReviewForAppointment(apptId)).isNotNull();

        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        EarlyInvitationService eis = new EarlyInvitationService(apptRepo, docRepo, invRepo, new BookingProperties());
        Appointment inQueueAppt = Appointment.builder().id(apptId).doctorId(docId).patientId(patId).status(AppointmentStatus.CONFIRMED).queueStatus(QueueStatus.CLAIMED).build();
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.of(inQueueAppt));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        assertThatThrownBy(() -> eis.send(docUserId, new EarlyInvitationRequest(apptId))).isInstanceOf(ConflictException.class);
        inQueueAppt.setQueueStatus(QueueStatus.SCHEDULED);
        when(invRepo.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        when(invRepo.save(any())).thenAnswer(inv -> { EarlyConsultationInvitation x = inv.getArgument(0); x.setId(UUID.randomUUID()); return x; });
        assertThat(eis.send(docUserId, new EarlyInvitationRequest(apptId)).getStatus()).isEqualTo(EarlyInvitationStatus.PENDING);

        UUID eiId = UUID.randomUUID();
        when(invRepo.findForUpdate(eiId)).thenReturn(Optional.of(EarlyConsultationInvitation.builder().id(eiId).appointmentId(apptId).patientId(patId)
                .status(EarlyInvitationStatus.PENDING).expiresAt(OffsetDateTime.now().plusMinutes(10)).build()));
        assertThat(eis.respond(patId, eiId, false).getStatus()).isEqualTo(EarlyInvitationStatus.DECLINED);
        when(invRepo.findByStatusAndExpiresAtBefore(eq(EarlyInvitationStatus.PENDING), any())).thenReturn(List.of(
                EarlyConsultationInvitation.builder().appointmentId(apptId).status(EarlyInvitationStatus.PENDING).build()));
        inQueueAppt.setEarlyInvitationStatus(EarlyInvitationStatus.PENDING);
        assertThat(eis.expire()).isEqualTo(1);

        QueueManagerService qms = new QueueManagerService(apptRepo, docRepo, mock(QueueAuditEventRepository.class), new BookingProperties());
        inQueueAppt.setEligibleForWaitingRoom(false);
        inQueueAppt.setQueueStatus(QueueStatus.SCHEDULED);
        inQueueAppt.setOriginalWindowStart(OffsetDateTime.now().minusMinutes(5));
        inQueueAppt.setOriginalWindowEnd(null);
        assertThat(qms.checkIn(patId, apptId).queueStatus()).isEqualTo(QueueStatus.WAITING);
        assertThat(qms.claim(docUserId, apptId).queueStatus()).isEqualTo(QueueStatus.DOCTOR_READY);
        assertThat(qms.release(docUserId, apptId).queueStatus()).isEqualTo(QueueStatus.WAITING);

        // 5. AdminDashboardService, AdminExportService, PharmacyOrderService
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        when(docRepo.findAll()).thenReturn(List.of(Doctor.builder().id(docId).fullName("D").specialty(null).build()));
        when(apptRepo.findAll()).thenReturn(List.of(
                Appointment.builder().doctorId(docId).status(AppointmentStatus.COMPLETED).build(),
                Appointment.builder().doctorId(docId).status(AppointmentStatus.NO_SHOW).build(),
                Appointment.builder().doctorId(docId).status(AppointmentStatus.CANCELLED).build()));
        when(poRepo.findAll()).thenReturn(List.of(PaymentOrder.builder().doctorId(docId).amountPaise(100L).status(PaymentOrder.Status.PAID).createdAt(Instant.now()).build()));
        when(refRepo.findAll()).thenReturn(List.of(PaymentRefund.builder().refundAmountPaise(50L).createdAt(Instant.now()).build()));
        AdminDashboardService ads = new AdminDashboardService(docRepo, userRepo, apptRepo, slotRepo, mock(HospitalRepository.class), poRepo, refRepo, mock(PaymentOutboxRepository.class));
        assertThat(ads.getAnalytics(1).cancellationMetrics().totalAppointments()).isEqualTo(3);

        when(apptRepo.findByCreatedAtBetween(any(), any(), any(Pageable.class))).thenReturn(new PageImpl<>(List.of(
                Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId).refundPercentage(100).build())));
        AdminExportService aes = new AdminExportService(apptRepo, poRepo, userRepo, docRepo, slotRepo, mock(EntityManager.class));
        StringWriter sw = new StringWriter();
        aes.streamAppointmentsCsv(null, null, null, sw);
        assertThat(AdminExportService.csvCell("\rhello")).isEqualTo("\"'\rhello\"");

        PharmacyOrderRepository pharmRepo = mock(PharmacyOrderRepository.class);
        PharmacyOrderService pos = new PharmacyOrderService(pharmRepo, rxRepo2, itemRepo2, docRepo, userRepo);
        UUID poOrderId = UUID.randomUUID();
        when(pharmRepo.findById(poOrderId)).thenReturn(Optional.of(PharmacyOrder.builder()
                .id(poOrderId).prescriptionId(rxId).patientId(patId).status(PharmacyOrderStatus.NEW).build()));
        when(rxRepo2.findById(rxId)).thenReturn(Optional.empty());
        assertThat(pos.dispense(docUserId, poOrderId).status()).isEqualTo(PharmacyOrderStatus.DISPENSED);
        assertThat(pos.markPickedUp(docUserId, poOrderId).status()).isEqualTo(PharmacyOrderStatus.PICKED_UP);

        // 6. QueueEmailService catch 61-62, FileController 72-74, PatientProfileController 51-67, ComplianceService 102, ClinicSeedRunner 264-270
        JavaMailSender mailSender = mock(JavaMailSender.class);
        when(mailSender.createMimeMessage()).thenReturn(new JavaMailSenderImpl().createMimeMessage());
        QueueEmailService qes = new QueueEmailService();
        ReflectionTestUtils.setField(qes, "mailSender", mailSender);
        ReflectionTestUtils.setField(qes, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(qes, "mailFrom", "bad email addr");
        ReflectionTestUtils.setField(qes, "productName", null);
        ReflectionTestUtils.setField(qes, "appBaseUrl", "https://app.test");
        qes.sendQueueAlertEmail(User.builder().id(patId).email("p@e.com").fullName("P").build(), "S", "H", "B", null, "C");

        FileStorageService fsMock = mock(FileStorageService.class);
        when(fsMock.loadAsResource("mem.bin")).thenReturn(new ByteArrayResource(new byte[] {1, 2}));
        FileController fc = new FileController(fsMock, docRepo, apptRepo);
        assertThat(fc.getFile("mem.bin").getHeaders().getContentType()).isEqualTo(MediaType.APPLICATION_OCTET_STREAM);

        User profUser = User.builder().id(patId).email("u@e.com").fullName("U").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(profUser));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        PatientProfileController ppc = new PatientProfileController(userRepo);
        AppUserPrincipal patPrincipal = new AppUserPrincipal(patId, "u@e.com", "h", "PATIENT", true);
        assertThat(ppc.update(patPrincipal, new UpdatePatientProfileRequest(
                "New Name", "+9199", LocalDate.of(2000, 1, 1), "MALE", "St", "City", "State", "380001", "EC", "+9188", "O+", "none", "none"))
                .data().bloodGroup()).isEqualTo("O+");
        assertThat(ppc.update(patPrincipal, new UpdatePatientProfileRequest(
                null, " ", null, " ", " ", " ", " ", " ", " ", " ", " ", " ", " "))
                .data().phone()).isNull();

        cur.setConsultationType(ConsultationType.VIDEO);
        cur.setUrgency(Urgency.ROUTINE);
        ComplianceService compSvc = new ComplianceService(userRepo, mock(RefreshTokenRepository.class), apptRepo, sessRepo,
                slotRepo, docRepo, rxRepo2, triageRepo, mock(TriageAttachmentRepository.class), mock(DoctorReviewRepository.class));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(cur));
        when(sessRepo.findByAppointmentIdIn(any())).thenReturn(List.of(ConsultationSession.builder().appointmentId(apptId).status(null).build()));
        assertThat(compSvc.exportUserData(patId).appointments()).hasSize(1);
        compSvc.deleteAccount(patId);

        ClinicSeedRunner csr = new ClinicSeedRunner();
        Doctor leaked = Doctor.builder().id(UUID.randomUUID()).fullName("Dr. Test Suite").build();
        when(docRepo.findAll()).thenReturn(List.of(leaked));
        ReflectionTestUtils.invokeMethod(csr, "cleanupLeakedTestRows", docRepo);
        doThrow(new RuntimeException("FK constraint")).when(docRepo).delete(leaked);
        ReflectionTestUtils.invokeMethod(csr, "cleanupLeakedTestRows", docRepo);
    }
}

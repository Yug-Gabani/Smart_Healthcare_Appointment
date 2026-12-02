package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.controller.FileController;
import com.group6.healthcare.clinic.dto.CreatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.CreateReviewRequest;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.dto.TriageRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.PharmacyOrder;
import com.group6.healthcare.clinic.entity.PharmacyOrderStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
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
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.entity.UserNotification;
import com.group6.healthcare.notification.repository.UserNotificationRepository;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentRefund;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.mail.internet.MimeMessage;
import jakarta.persistence.EntityManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.core.io.Resource;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.io.IOException;
import java.io.StringWriter;
import java.math.BigDecimal;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.OffsetDateTime;
import java.time.temporal.ChronoUnit;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doReturn;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class FinalClinicServicesBranchSweepTest {

    @TempDir
    Path tempDir;

    @Test
    void coversAdminDashboardAndExportBranches() throws Exception {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        HospitalRepository hospRepo = mock(HospitalRepository.class);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        PaymentOutboxRepository outboxRepo = mock(PaymentOutboxRepository.class);

        AdminDashboardService dash = new AdminDashboardService(
                docRepo, userRepo, apptRepo, slotRepo, hospRepo, poRepo, refRepo, outboxRepo);

        UUID docId = UUID.randomUUID();
        Doctor docBlankSpec = Doctor.builder().id(docId).fullName("Doc").specialty("  ").consultationFee(null).build();
        when(docRepo.findAll()).thenReturn(List.of(docBlankSpec));

        // Analytics with empty appointments + non-revenue/null amount/out-of-window orders & refunds
        when(apptRepo.findAll()).thenReturn(List.of());
        PaymentOrder oNullAmt = PaymentOrder.builder().doctorId(docId).status(PaymentOrder.Status.PAID).amountPaise(null).build();
        PaymentOrder oOutWin = PaymentOrder.builder().doctorId(UUID.randomUUID()).status(PaymentOrder.Status.PAID).amountPaise(1000L).build();
        oOutWin.setCreatedAt(Instant.now().minus(900, ChronoUnit.DAYS));
        PaymentOrder oNullDate = PaymentOrder.builder().doctorId(docId).status(PaymentOrder.Status.PARTIALLY_REFUNDED).amountPaise(2000L).build();
        oNullDate.setCreatedAt(null);
        when(poRepo.findAll()).thenReturn(List.of(oNullAmt, oOutWin, oNullDate));

        PaymentRefund rNull = PaymentRefund.builder().refundAmountPaise(null).build();
        PaymentRefund rOld = PaymentRefund.builder().refundAmountPaise(500L).build();
        rOld.setCreatedAt(Instant.now().minus(900, ChronoUnit.DAYS));
        when(refRepo.findAll()).thenReturn(List.of(rNull, rOld));
        assertEquals(0.0, dash.getAnalytics(3).cancellationMetrics().completionRatePct());

        // EXPIRED appointment + getOverview/getAllAppointments null fee branches
        Appointment expAppt = Appointment.builder().id(UUID.randomUUID()).doctorId(docId).patientId(UUID.randomUUID())
                .slotId(UUID.randomUUID()).status(AppointmentStatus.EXPIRED).build();
        when(apptRepo.findAll()).thenReturn(List.of(expAppt));
        when(apptRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(expAppt));
        when(docRepo.findAllById(any())).thenReturn(List.of(docBlankSpec));
        assertNotNull(dash.getAnalytics(3));
        assertNotNull(dash.getAllAppointments());
        when(poRepo.findAll()).thenReturn(List.of(
                PaymentOrder.builder().doctorId(docId).status(PaymentOrder.Status.PAID).amountPaise(1000L).build()));
        when(refRepo.findAll()).thenReturn(List.of(
                PaymentRefund.builder().refundAmountPaise(100L).build()));
        assertNotNull(dash.getOverview());

        // AdminExportService branches
        EntityManager em = mock(EntityManager.class);
        AdminExportService export = new AdminExportService(apptRepo, poRepo, userRepo, docRepo, slotRepo, em);
        assertThrows(BusinessRuleException.class,
                () -> export.validateDateRange(LocalDate.of(2026, 2, 1), LocalDate.of(2026, 1, 1)));
        export.validateDateRange(null, LocalDate.of(2026, 1, 1));
        export.validateDateRange(LocalDate.of(2026, 1, 1), null);

        Doctor fullDoc = Doctor.builder().id(UUID.randomUUID()).fullName("A").specialty("Cardio").hospital("H1").consultationFee(new BigDecimal("600")).build();
        Appointment aMissingDoc = Appointment.builder().id(UUID.randomUUID()).doctorId(UUID.randomUUID()).patientId(UUID.randomUUID()).build();
        when(docRepo.findAllById(any())).thenReturn(List.of(fullDoc, docBlankSpec));
        when(apptRepo.findByCreatedAtBetween(any(), any(), any()))
                .thenReturn(new PageImpl<>(List.of(), PageRequest.of(0, 200), 250))
                .thenReturn(new PageImpl<>(List.of(aMissingDoc), PageRequest.of(1, 200), 250));
        export.streamAppointmentsCsv(null, null, null, new StringWriter());

        when(poRepo.findByCreatedAtBetweenAndStatus(any(), any(), any(), any()))
                .thenReturn(new PageImpl<>(List.of(), PageRequest.of(0, 200), 250))
                .thenReturn(new PageImpl<>(List.of(oNullAmt), PageRequest.of(1, 200), 250));
        export.streamTransactionsCsv(LocalDate.now(), LocalDate.now(), PaymentOrder.Status.PAID, new StringWriter());

        assertEquals("\"a\"\"b\"", AdminExportService.csvCell("a\"b"));
        assertEquals("\"a\nb\"", AdminExportService.csvCell("a\nb"));
        assertEquals("\"a\rb\"", AdminExportService.csvCell("a\rb"));
        assertEquals("\"a,b\"", AdminExportService.csvCell("a,b"));
    }

    @Test
    void coversPrescriptionServicePdfQueueEarlyInvitationAndSchedulerBranches() {
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        UserRepository userRepo = mock(UserRepository.class);

        PrescriptionService rxSvc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID rxId = UUID.randomUUID();

        // Missing doctor/appointment/prescription lambdas
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.empty());
        assertThrows(BusinessRuleException.class, () -> rxSvc.createDraft(docUserId,
                new CreatePrescriptionRequest(apptId, "n", List.of(new PrescriptionItemDto(null, "Drug", "5mg", "OD", "5d", null, null)))));

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Doc").registrationNumber(" ").build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> rxSvc.createDraft(docUserId,
                new CreatePrescriptionRequest(apptId, "n", List.of(new PrescriptionItemDto(null, "Drug", "5mg", "OD", "5d", null, List.of())))));

        when(rxRepo.findById(rxId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> rxSvc.get(rxId, patId, null));
        assertThrows(ResourceNotFoundException.class, () -> rxSvc.sign(docUserId, rxId));

        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> rxSvc.listForAppointment(apptId, patId, null));

        // Voiding with missing voidOf + listForAppointment patient DRAFT hidden + non-empty timings + blank doctor id license
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        Prescription signedRx = Prescription.builder().id(rxId).appointmentId(apptId).doctorId(docId).patientId(patId)
                .status(PrescriptionStatus.SIGNED).build();
        Prescription draftRx = Prescription.builder().id(UUID.randomUUID()).appointmentId(apptId).doctorId(docId).patientId(patId)
                .status(PrescriptionStatus.DRAFT).build();
        Prescription voidNoRef = Prescription.builder().id(UUID.randomUUID()).appointmentId(apptId).doctorId(docId).patientId(patId)
                .status(PrescriptionStatus.VOIDED).voidOf(null).build();
        when(rxRepo.findByAppointmentIdOrderByCreatedAtAsc(apptId)).thenReturn(List.of(voidNoRef));
        when(rxRepo.save(any())).thenReturn(signedRx).thenAnswer(inv -> inv.getArgument(0));
        UUID missingRxId = UUID.randomUUID();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(signedRx));
        when(rxRepo.findById(missingRxId)).thenReturn(Optional.empty());
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(any())).thenReturn(List.of());
        assertThrows(ResourceNotFoundException.class, () -> ReflectionTestUtils.invokeMethod(rxSvc, "load", missingRxId, doc));

        assertNotNull(rxSvc.createDraft(docUserId, new CreatePrescriptionRequest(
                apptId, "n", List.of(new PrescriptionItemDto(null, "Drug", "5mg", "OD", "5d", "note", List.of(MealTiming.AFTER_DINNER))))));
        assertEquals(1, rxSvc.listForAppointment(apptId, patId, null).size());
        assertNotNull(ReflectionTestUtils.invokeMethod(rxSvc, "hydrate", signedRx, Doctor.builder().id(null).build()));

        // PrescriptionPdfService branches (blank license, instructions, followUpNotes, signed/unsigned, null items, MealTiming.UNSPECIFIED)
        PrescriptionPdfService pdfSvc = new PrescriptionPdfService();
        PrescriptionResponse signedWithBlank = new PrescriptionResponse(
                null, apptId, patId, "Pat", docId, "Doc", "Cardio", "Hosp", "  ",
                PrescriptionStatus.SIGNED, OffsetDateTime.now(), null, null, "  ", 5, "   ",
                List.of(new PrescriptionItemDto(null, "Aspirin", "75mg", "OD", "30d", "  ",
                        java.util.Arrays.asList(null, MealTiming.UNSPECIFIED, MealTiming.BEFORE_BREAKFAST, MealTiming.AFTER_DINNER))),
                OffsetDateTime.now(), OffsetDateTime.now());
        assertTrue(pdfSvc.render(signedWithBlank).length > 100);

        PrescriptionResponse unsignedNoCreatedAt = new PrescriptionResponse(
                rxId, null, patId, "Pat", docId, "Doc", null, null, "REG-1",
                PrescriptionStatus.SIGNED, null, null, null, "Note", 5, "Check BP",
                null, null, null);
        assertTrue(pdfSvc.render(unsignedNoCreatedAt).length > 100);

        // QueueEmailService branches
        JavaMailSender mailSender = mock(JavaMailSender.class);
        MimeMessage mimeMsg = mock(MimeMessage.class);
        when(mailSender.createMimeMessage()).thenReturn(mimeMsg);
        QueueEmailService qMail = new QueueEmailService();
        ReflectionTestUtils.setField(qMail, "mailSender", mailSender);
        ReflectionTestUtils.setField(qMail, "mailUsername", " ");
        ReflectionTestUtils.setField(qMail, "appBaseUrl", "http://localhost:5173/");
        qMail.sendQueueAlertEmail(null, "S", "H", "B", "/p", "Go");
        qMail.sendQueueAlertEmail(User.builder().email("  ").build(), "S", "H", "B", "/p", "Go");
        qMail.sendQueueAlertEmail(User.builder().email("u@e.com").fullName(" ").build(), "S", "H", "B", "relative", "Go");

        ReflectionTestUtils.setField(qMail, "mailUsername", "user@smtp.com");
        ReflectionTestUtils.setField(qMail, "mailFrom", "custom@pulsecare.com");
        qMail.sendQueueAlertEmail(User.builder().id(patId).email("u@e.com").fullName(" ").build(), "S", "H", "B", "/ok", "Go");
        ReflectionTestUtils.setField(qMail, "mailFrom", "no-reply@pulsecare.app");
        qMail.sendQueueAlertEmail(User.builder().id(patId).email("u@e.com").fullName(null).build(), "S", "H", "B", "/ok", "Go");
        ReflectionTestUtils.setField(qMail, "mailFrom", "   ");
        ReflectionTestUtils.setField(qMail, "productName", "");
        qMail.sendQueueAlertEmail(User.builder().id(patId).email("u@e.com").fullName("John Doe").build(), "S", "H", "B", "/ok", "Go");

        // QueueManagerService branches
        QueueAuditEventRepository auditRepo = mock(QueueAuditEventRepository.class);
        BookingProperties props = new BookingProperties();
        QueueManagerService qMgr = new QueueManagerService(apptRepo, docRepo, auditRepo, props);
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> qMgr.claim(docUserId, apptId));

        Appointment closedWindow = Appointment.builder().id(apptId).patientId(patId).doctorId(docId)
                .status(AppointmentStatus.CONFIRMED).eligibleForWaitingRoom(false)
                .checkInOpenAt(OffsetDateTime.now().plusHours(1)).originalWindowStart(OffsetDateTime.now().minusHours(5)).build();
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.of(closedWindow));
        assertThrows(BusinessRuleException.class, () -> qMgr.checkIn(patId, apptId));
        closedWindow.setEligibleForWaitingRoom(true);
        assertThrows(BusinessRuleException.class, () -> qMgr.release(docUserId, apptId));
        closedWindow.setCheckInOpenAt(OffsetDateTime.now().minusMinutes(5));
        closedWindow.setQueueStatus(QueueStatus.IN_PROGRESS);
        assertThrows(ConflictException.class, () -> qMgr.claim(docUserId, apptId));
        when(apptRepo.findByDoctorIdAndQueueStatusInOrderByClinicalPriorityDescCheckedInAtAsc(any(), anyList()))
                .thenReturn(List.of(Appointment.builder().status(AppointmentStatus.CANCELLED).build()));
        assertTrue(qMgr.active(docUserId).isEmpty());

        // EarlyInvitationService & AppointmentLifecycleScheduler branches
        EarlyConsultationInvitationRepository invRepo = mock(EarlyConsultationInvitationRepository.class);
        EarlyInvitationService invSvc = new EarlyInvitationService(apptRepo, docRepo, invRepo, props);
        Appointment noShow = Appointment.builder().id(apptId).doctorId(docId).patientId(patId).status(AppointmentStatus.NO_SHOW).build();
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.of(noShow));
        assertThrows(BusinessRuleException.class, () -> invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));
        noShow.setStatus(AppointmentStatus.EXPIRED);
        assertThrows(BusinessRuleException.class, () -> invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));

        noShow.setStatus(AppointmentStatus.BOOKED);
        noShow.setQueueStatus(QueueStatus.DOCTOR_READY);
        assertThrows(ConflictException.class, () -> invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));
        noShow.setQueueStatus(QueueStatus.IN_PROGRESS);
        assertThrows(ConflictException.class, () -> invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));

        noShow.setQueueStatus(QueueStatus.SCHEDULED);
        ReflectionTestUtils.setField(invSvc, "queueEmailService", qMail);
        ReflectionTestUtils.setField(invSvc, "users", userRepo);
        when(invRepo.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        when(invRepo.save(any())).thenAnswer(inv -> {
            EarlyConsultationInvitation row = inv.getArgument(0);
            if (row.getId() == null) row.setId(UUID.randomUUID());
            return row;
        });
        assertNotNull(invSvc.send(docUserId, new EarlyInvitationRequest(apptId)));

        UUID invId = UUID.randomUUID();
        EarlyConsultationInvitation pendInv = EarlyConsultationInvitation.builder()
                .id(invId).appointmentId(apptId).patientId(patId).status(EarlyInvitationStatus.PENDING)
                .expiresAt(OffsetDateTime.now().plusMinutes(10)).build();
        when(invRepo.findForUpdate(invId)).thenReturn(Optional.of(pendInv));
        when(apptRepo.findForUpdate(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> invSvc.respond(patId, invId, true));

        Appointment declinedAppt = Appointment.builder().id(apptId).earlyInvitationStatus(EarlyInvitationStatus.DECLINED).build();
        when(invRepo.findByStatusAndExpiresAtBefore(any(), any())).thenReturn(List.of(pendInv));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(declinedAppt));
        assertEquals(1, invSvc.expire());

        AppointmentLifecycleScheduler sched = new AppointmentLifecycleScheduler(apptRepo, invSvc);
        ReflectionTestUtils.setField(sched, "bookingProperties", null);
        when(apptRepo.findQueueStatusBefore(any(), any())).thenReturn(List.of(declinedAppt));
        when(apptRepo.findLiveAppointmentsPastCutoff(any())).thenReturn(List.of());
        sched.sweepElapsedAppointments();
    }

    @Test
    void coversDoctorFileStorageHospitalTriageRedisNotificationAndReviewBranches() throws Exception {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        DoctorScheduleTemplateRepository tmplRepo = mock(DoctorScheduleTemplateRepository.class);
        SlotGeneratorService slotGen = mock(SlotGeneratorService.class);

        DoctorService docSvc = new DoctorService(docRepo, slotRepo, winRepo);
        Doctor d1 = Doctor.builder().id(UUID.randomUUID()).fullName("D").reviewCount(null).build();
        when(docRepo.findApprovedOrderByRatingDescFullNameAsc()).thenReturn(List.of(d1));
        when(docRepo.searchByFilters(any(), any())).thenReturn(List.of(d1));
        when(docRepo.findById(d1.getId())).thenReturn(Optional.of(d1));
        when(slotRepo.findOpenSlotsLimited(any(), any(), any())).thenReturn(List.of(new DoctorSlot(), new DoctorSlot(), new DoctorSlot(), new DoctorSlot(), new DoctorSlot(), new DoctorSlot(), new DoctorSlot(), new DoctorSlot()));
        when(slotRepo.findOpenSlots(any(), any())).thenReturn(List.of());
        when(slotRepo.findActiveSlotsBetween(any(), any(), any())).thenReturn(List.of());

        assertFalse(docSvc.listDoctors("  ", null).isEmpty());
        assertFalse(docSvc.listDoctors("Cardio", null).isEmpty());
        assertFalse(docSvc.listDoctors(null, UUID.randomUUID()).isEmpty());
        ReflectionTestUtils.setField(docSvc, "templateRepository", tmplRepo);
        ReflectionTestUtils.setField(docSvc, "slotGenerator", null);
        docSvc.replenishAllApprovedDoctors();
        docSvc.listOpenSlots(d1.getId());

        // SlotGeneratorService active existing slot branch
        DoctorLeaveRepository leaveRepo = mock(DoctorLeaveRepository.class);
        SlotGeneratorService realSlotGen = new SlotGeneratorService(tmplRepo, slotRepo, leaveRepo);
        DoctorScheduleTemplate tmpl = DoctorScheduleTemplate.builder()
                .dayOfWeek(LocalDate.now(java.time.ZoneId.of("Asia/Kolkata")).plusDays(1).getDayOfWeek().getValue())
                .startTime(LocalTime.of(9, 0)).endTime(LocalTime.of(9, 30)).slotDurationMinutes(30).build();
        when(tmplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(d1.getId())).thenReturn(List.of(tmpl));
        when(leaveRepo.findOverlappingLeaves(any(), any(), any())).thenReturn(List.of());
        when(slotRepo.findByDoctorIdAndSlotAt(any(), any()))
                .thenReturn(Optional.of(DoctorSlot.builder().active(true).build()));
        assertEquals(0, realSlotGen.regenerate(d1.getId(), 3));

        // AdminDoctorService branches (userId present, user null, reviewCount null)
        UserRepository userRepo = mock(UserRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        AdminDoctorService adminDocSvc = new AdminDoctorService(docRepo, tmplRepo, userRepo, apptRepo);
        Doctor dWithNullUser = Doctor.builder().id(UUID.randomUUID()).userId(UUID.randomUUID()).reviewCount(null).status(DoctorStatus.PENDING).build();
        when(docRepo.findByStatus(DoctorStatus.PENDING)).thenReturn(List.of(dWithNullUser));
        when(userRepo.findById(any())).thenReturn(Optional.empty());
        assertNull(adminDocSvc.listByStatus(DoctorStatus.PENDING).get(0).email());

        // DoctorProfileService deleteLeave missing lambda
        DoctorProfileService profSvc = new DoctorProfileService(docRepo, tmplRepo, slotRepo, leaveRepo, realSlotGen);
        when(docRepo.findByUserId(any())).thenReturn(Optional.of(d1));
        when(leaveRepo.findById(any())).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> profSvc.deleteLeave(UUID.randomUUID(), UUID.randomUUID()));

        // DoctorReviewService branches
        DoctorReviewRepository revRepo = mock(DoctorReviewRepository.class);
        DoctorReviewService revSvc = new DoctorReviewService(revRepo, apptRepo, docRepo, userRepo);
        UUID patId = UUID.randomUUID();
        UUID revApptId = UUID.randomUUID();
        when(apptRepo.findById(revApptId)).thenReturn(Optional.of(Appointment.builder()
                .id(revApptId).patientId(patId).doctorId(d1.getId()).status(AppointmentStatus.COMPLETED).build()));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName(null).build()));
        when(revRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertEquals("Patient", revSvc.createReview(patId, revApptId, new CreateReviewRequest(5, "Good", "kind", false)).patientName());
        when(docRepo.findById(d1.getId())).thenReturn(Optional.empty());
        assertTrue(revSvc.getReviewsForDoctor(d1.getId()).isEmpty());

        // HospitalService filter branches ("0" and blank and whitespace)
        HospitalRepository hospRepo = mock(HospitalRepository.class);
        HospitalService hospSvc = new HospitalService(hospRepo);
        Hospital hosp = Hospital.builder().id(UUID.randomUUID()).name("H").specialties(" , 0 , Cardiology , Cardio ").build();
        when(hospRepo.findById(hosp.getId())).thenReturn(Optional.of(hosp));
        assertEquals(2, hospSvc.get(hosp.getId()).specialties().size());

        // TriageService branches
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        TriageService triageSvc = new TriageService(triageRepo, new ObjectMapper());
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        ReflectionTestUtils.setField(triageSvc, "restClient", builder.build());
        ReflectionTestUtils.setField(triageSvc, "aiServiceUrl", "http://ai.local");
        when(triageRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        server.expect(requestTo("http://ai.local/triage-assess")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"urgency\":\"ROUTINE\",\"rationale\":\"ok\",\"suggested_specialty\":\"General\",\"red_flags\":[],\"recommended_actions\":[],\"confidence\":0.9,\"ai_powered\":false}", MediaType.APPLICATION_JSON));
        assertFalse(triageSvc.assess(patId, new TriageRequest("Headache", List.of(), 1, 8, false, false, false)).aiPowered());
        server.reset();
        server.expect(requestTo("http://ai.local/triage-assess")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"urgency\":\"ROUTINE\",\"rationale\":\"ok\",\"suggested_specialty\":\"General\",\"red_flags\":[],\"recommended_actions\":[],\"confidence\":0.9,\"ai_powered\":null}", MediaType.APPLICATION_JSON));
        assertFalse(triageSvc.assess(patId, new TriageRequest("Pain", List.of("chest tightness"), 1, 2, false, false, false)).aiPowered());
        assertEquals("[]", ReflectionTestUtils.invokeMethod(triageSvc, "writeJson", (List<String>) null));

        // FileStorageService & FileController branches
        TriageAttachmentRepository attRepo = mock(TriageAttachmentRepository.class);
        FileStorageService fsSvc = new FileStorageService(tempDir.toString(), "f", attRepo, Optional.empty());
        when(attRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        MockMultipartFile noName = new MockMultipartFile("file", " ", null, "hello".getBytes());
        assertNotNull(fsSvc.storeFile(patId, noName, "  ", null, null));

        UUID missAtt = UUID.randomUUID();
        when(attRepo.findById(missAtt)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> fsSvc.deleteAttachment(patId, missAtt, false));

        Path traversal = tempDir.resolve("escape_target.txt");
        TriageAttachment outside = TriageAttachment.builder().id(UUID.randomUUID()).patientId(patId)
                .storedFileName("../" + traversal.getFileName()).build();
        when(attRepo.findById(outside.getId())).thenReturn(Optional.of(outside));
        fsSvc.deleteAttachment(patId, outside.getId(), true);

        Files.writeString(tempDir.resolve("file.unknownbin"), "abc");
        FileStorageService mockFs = mock(FileStorageService.class);
        Resource mockRes = mock(Resource.class);
        when(mockRes.getFile()).thenThrow(new IOException("virtual res"));
        when(mockRes.getFilename()).thenReturn("blob.bin");
        when(mockFs.loadAsResource("blob.bin")).thenReturn(mockRes);
        FileController fileCtrl = new FileController(mockFs, docRepo, apptRepo);
        assertEquals("application/octet-stream", fileCtrl.getFile("blob.bin").getHeaders().getContentType().toString());
        when(docRepo.findByUserId(patId)).thenReturn(Optional.empty());
        assertThrows(AccessDeniedException.class,
                () -> fileCtrl.getPatientAttachments(new AppUserPrincipal(patId, "d@e.com", "pw", "DOCTOR", true), UUID.randomUUID()));

        // RedisSlotReservationService branches
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        ValueOperations<String, String> vOps = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(vOps);
        RedisSlotReservationService redisSvc = new RedisSlotReservationService();
        ReflectionTestUtils.setField(redisSvc, "redisTemplate", redis);
        UUID s1 = UUID.randomUUID();
        UUID holderId = UUID.randomUUID();
        when(vOps.setIfAbsent(anyString(), anyString(), any())).thenReturn(false);
        when(vOps.get(anyString())).thenReturn(holderId.toString());
        when(redis.getExpire(anyString())).thenReturn(-1L);
        assertFalse(redisSvc.acquireHold(s1, patId, null).heldByYou());
        assertFalse(redisSvc.isSlotAvailableForPatient(s1, null));
        assertFalse(redisSvc.getHoldMetadata(s1, null).heldByYou());
        when(redis.getExpire(anyString())).thenReturn(null);
        assertEquals(0L, redisSvc.getHoldMetadata(s1, holderId).remainingSeconds());
        when(redis.execute(any(), anyList(), any())).thenReturn(null).thenReturn(0L);
        assertFalse(redisSvc.releaseHold(s1, patId));
        assertFalse(redisSvc.releaseHold(s1, patId));

        RedisSlotReservationService localRedis = new RedisSlotReservationService();
        @SuppressWarnings("unchecked")
        java.util.Map<UUID, Object> localMap = (java.util.Map<UUID, Object>) ReflectionTestUtils.getField(localRedis, "localHoldMap");
        assertNotNull(localMap);
        Class<?> lhCls = Class.forName(RedisSlotReservationService.class.getName() + "$LocalHold");
        var ctor = lhCls.getDeclaredConstructors()[0];
        ctor.setAccessible(true);
        localMap.put(s1, ctor.newInstance(holderId, Instant.now().minusSeconds(30)));
        assertTrue(localRedis.isSlotAvailableForPatient(s1, patId));
        assertFalse(localRedis.getHoldMetadata(s1, patId).onHold());
        assertTrue(localRedis.acquireHold(s1, patId, 300L).heldByYou());
        assertTrue(localRedis.getHoldMetadata(s1, null).onHold());
        assertTrue(localRedis.isSlotAvailableForPatient(s1, patId));

        // UserNotificationService branches
        UserNotificationRepository notifRepo = mock(UserNotificationRepository.class);
        UserNotificationService notifSvc = new UserNotificationService(notifRepo);
        assertNull(notifSvc.notifyOnce(null, NotificationType.SYSTEM, "t", "m", "/a", "r"));
        when(notifRepo.findById(any())).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> notifSvc.markAsRead(patId, UUID.randomUUID()));
        UserNotification alreadyRead = UserNotification.builder().id(UUID.randomUUID()).userId(patId).read(true).build();
        when(notifRepo.findById(alreadyRead.getId())).thenReturn(Optional.of(alreadyRead));
        assertTrue(notifSvc.markAsRead(patId, alreadyRead.getId()).read());
    }
}

package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest;
import com.group6.healthcare.clinic.dto.CreatePrescriptionRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionItemDto;
import com.group6.healthcare.clinic.dto.ReplaceScheduleRequest;
import com.group6.healthcare.clinic.dto.ScheduleTemplateDto;
import com.group6.healthcare.clinic.dto.UpdateDoctorProfileRequest;
import com.group6.healthcare.clinic.dto.UpdatePrescriptionRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.clinic.seed.HospitalCsvLoader;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.repository.UserNotificationRepository;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.persistence.EntityManager;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.data.domain.PageImpl;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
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
import static org.mockito.ArgumentMatchers.anyLong;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class FinalBackendLineBranchSweep2Test {

    @Test
    void appointmentAndConsultationServicesSweep() {
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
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
        UserNotificationService notifSvc = mock(UserNotificationService.class);
        RedisSlotReservationService redisSvc = mock(RedisSlotReservationService.class);

        AppointmentService svc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsSvc);
        ReflectionTestUtils.setField(svc, "appointmentWindowRepository", winRepo);
        ReflectionTestUtils.setField(svc, "notificationService", notifSvc);
        ReflectionTestUtils.setField(svc, "redisSlotReservationService", redisSvc);

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. A").specialty("Cardio").build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusDays(1)).booked(false).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(slot));
        when(redisSvc.isSlotAvailableForPatient(slotId, patId)).thenReturn(true);
        when(apptRepo.save(any())).thenAnswer(inv -> {
            Appointment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(apptId);
            return a;
        });

        // BookingProperties requirePaidOrder=true with missing paymentOrderRepo throws
        BookingProperties props = new BookingProperties();
        props.setRequirePaidOrder(true);
        ReflectionTestUtils.setField(svc, "bookingProperties", props);
        assertThatThrownBy(() -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, UUID.randomUUID())))
                .isInstanceOf(BusinessRuleException.class);

        // requirePaidOrder=false with non-null paymentOrderId + attachments -> links attachments + full window
        props.setRequirePaidOrder(false);
        ReflectionTestUtils.setField(svc, "paymentOrderRepository", poRepo);
        OffsetDateTime winStart = slot.getSlotAt().withMinute(0).withSecond(0).withNano(0);
        AppointmentWindow fullWin = AppointmentWindow.builder()
                .id(winId).doctorId(docId).windowDate(winStart.toLocalDate())
                .windowStart(winStart).windowEnd(winStart.plusHours(1))
                .capacity(6).bookedCount(5).status(AppointmentWindowStatus.OPEN).build();
        when(winRepo.findByDoctorIdAndWindowStartAndWindowEnd(any(), any(), any())).thenReturn(Optional.of(fullWin));
        when(winRepo.findForUpdate(winId)).thenReturn(Optional.of(fullWin));

        UUID attId = UUID.randomUUID();
        UUID payOrderId = UUID.randomUUID();
        when(poRepo.findById(payOrderId)).thenReturn(Optional.empty());
        svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, List.of(attId), payOrderId));
        verify(fsSvc).linkAttachmentsToAppointment(List.of(attId), apptId);
        assertThat(fullWin.getStatus()).isEqualTo(AppointmentWindowStatus.FULL);

        // doctorAction START sends CALL_INVITATION notification
        Appointment booked = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .appointmentWindowId(winId).consultationType(ConsultationType.VIDEO).status(AppointmentStatus.BOOKED)
                .urgency(Urgency.ROUTINE).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(booked));
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null));
        verify(notifSvc).notifyOnce(patId, NotificationType.CALL_INVITATION, "Dr. A started your video call",
                "Your consultation room is active now. Click to join.", "/consultation/" + apptId, apptId.toString());

        // cancel wrong patient throws, right patient decrements window FULL -> OPEN
        assertThatThrownBy(() -> svc.cancel(UUID.randomUUID(), apptId)).isInstanceOf(BusinessRuleException.class);
        svc.cancel(patId, apptId);
        assertThat(fullWin.getStatus()).isEqualTo(AppointmentWindowStatus.OPEN);

        // ConsultationService: start WAITING->IN_PROGRESS, end COMPLETED throws, pollSignals Redis & local, expire without txManager
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        booked.setStatus(AppointmentStatus.CONFIRMED);
        slot.setSlotAt(OffsetDateTime.now().plusMinutes(5));
        ConsultationSession waiting = ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId)
                .roomId("r1").status(ConsultationSessionStatus.WAITING).build();
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(waiting));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        cs.startConsultation(apptId, patId);
        assertThat(waiting.getStatus()).isEqualTo(ConsultationSessionStatus.IN_PROGRESS);

        waiting.setStatus(ConsultationSessionStatus.COMPLETED);
        assertThatThrownBy(() -> cs.endConsultation(apptId, docUserId, new ConsultationEndRequest("t", "d", "o", "a", "f")))
                .isInstanceOf(BusinessRuleException.class);

        StringRedisTemplate redisTpl = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ZSetOperations<String, String> zSet = mock(ZSetOperations.class);
        when(redisTpl.opsForZSet()).thenReturn(zSet);
        when(zSet.rangeByScore(anyString(), anyDouble(), anyDouble())).thenReturn(Set.of(
                "{\"type\":\"CHAT\",\"senderId\":\"" + patId + "\",\"senderRole\":\"PATIENT\",\"payload\":\"{}\",\"timestamp\":50}"));
        ReflectionTestUtils.setField(cs, "redisTemplate", redisTpl);
        assertThat(cs.pollSignals(apptId, docUserId, 10L)).hasSize(1);

        // expireAppointmentIfElapsed without transactionManager
        slot.setSlotAt(OffsetDateTime.now().minusHours(2));
        ReflectionTestUtils.invokeMethod(cs, "expireAppointmentIfElapsed", booked, slot.getSlotAt());
        assertThat(booked.getStatus()).isEqualTo(AppointmentStatus.EXPIRED);
    }

    @Test
    void doctorProfileAdminExportPrescriptionAndHelpersSweep(@TempDir Path tempDir) throws Exception {
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorScheduleTemplateRepository tplRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorLeaveRepository leaveRepo = mock(DoctorLeaveRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        SlotGeneratorService slotGen = new SlotGeneratorService(tplRepo, slotRepo, leaveRepo);
        RedisSlotReservationService redisHold = mock(RedisSlotReservationService.class);

        DoctorProfileService dps = new DoctorProfileService(docRepo, tplRepo, slotRepo, leaveRepo, slotGen);
        ReflectionTestUtils.setField(dps, "appointmentRepository", apptRepo);
        ReflectionTestUtils.setField(dps, "redisSlotReservationService", redisHold);

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. P").specialty("Med")
                .status(DoctorStatus.PENDING).registrationNumber("REG-1").build();
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));

        assertThatThrownBy(() -> dps.updateMyProfile(docUserId, new UpdateDoctorProfileRequest(
                "Dr. P", null, null, null, null, null, null, null, null, null))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.replaceSchedule(docUserId, new ReplaceScheduleRequest(List.of())))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.addAdHocSlot(docUserId, OffsetDateTime.now().plusDays(1)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(LocalDate.now(), LocalDate.now(), "r")))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.resubmitForReview(docUserId)).isInstanceOf(BusinessRuleException.class);

        doc.setStatus(DoctorStatus.APPROVED);
        assertThatThrownBy(() -> dps.replaceSchedule(docUserId, new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 1, LocalTime.of(12, 0), LocalTime.of(9, 0), 30)))))
                .isInstanceOf(BusinessRuleException.class);

        OffsetDateTime pastSlot = OffsetDateTime.now().minusHours(1);
        assertThatThrownBy(() -> dps.addAdHocSlot(docUserId, pastSlot)).isInstanceOf(BusinessRuleException.class);
        OffsetDateTime futureSlot = OffsetDateTime.now().plusDays(2);
        when(slotRepo.existsByDoctorIdAndSlotAt(docId, futureSlot)).thenReturn(false);
        when(leaveRepo.isDoctorOnLeave(docId, futureSlot.atZoneSameInstant(java.time.ZoneId.of("Asia/Kolkata")).toLocalDate())).thenReturn(true);
        assertThatThrownBy(() -> dps.addAdHocSlot(docUserId, futureSlot)).isInstanceOf(BusinessRuleException.class);

        // Leave validation guards & deleteLeave wrong doctor
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(
                LocalDate.now().plusDays(2), LocalDate.now().plusDays(1), null))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(
                LocalDate.now().minusDays(2), LocalDate.now().minusDays(1), null))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(
                LocalDate.now().minusDays(1), LocalDate.now().plusDays(1), null))).isInstanceOf(BusinessRuleException.class);

        LocalDate ld = LocalDate.now().plusDays(3);
        when(apptRepo.findLiveByDoctorAndSlotBetween(any(), any(), any())).thenReturn(List.of(new Appointment()));
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(ld, ld, null)))
                .isInstanceOf(ConflictException.class);
        when(apptRepo.findLiveByDoctorAndSlotBetween(any(), any(), any())).thenReturn(List.of());
        when(leaveRepo.findOverlappingLeaves(docId, ld, ld)).thenReturn(List.of(new DoctorLeave()));
        assertThatThrownBy(() -> dps.createLeave(docUserId, new CreateDoctorLeaveRequest(ld, ld, null)))
                .isInstanceOf(ConflictException.class);

        when(leaveRepo.findOverlappingLeaves(docId, ld, ld)).thenReturn(List.of());
        when(leaveRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        assertThat(dps.createLeave(docUserId, new CreateDoctorLeaveRequest(ld, ld, " ")).reason()).isEqualTo("Scheduled leave");

        UUID leaveId = UUID.randomUUID();
        when(leaveRepo.findById(leaveId)).thenReturn(Optional.of(DoctorLeave.builder().id(leaveId).doctorId(UUID.randomUUID()).build()));
        assertThatThrownBy(() -> dps.deleteLeave(docUserId, leaveId)).isInstanceOf(BusinessRuleException.class);

        // SlotGeneratorService 1-arg overload & DoctorService guards
        slotGen.regenerate(docId);
        DoctorService ds = new DoctorService(docRepo, slotRepo, mock(AppointmentWindowRepository.class));
        ds.replenishForwardSlots(doc, 7);
        when(docRepo.findById(any())).thenReturn(Optional.empty());
        assertThatThrownBy(() -> ds.getDoctor(UUID.randomUUID())).isInstanceOf(ResourceNotFoundException.class);
        ReflectionTestUtils.setField(ds, "templateRepository", tplRepo);
        ReflectionTestUtils.setField(ds, "slotGenerator", slotGen);
        when(tplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());
        ds.replenishForwardSlots(doc, 5);
        when(docRepo.searchByFilters("Cardio", null)).thenReturn(List.of(doc));
        when(slotRepo.findOpenSlotsLimited(any(), any(), any())).thenReturn(List.of());
        assertThat(ds.listDoctors("Cardio")).hasSize(1);

        // AdminDashboardService: BOOKED, CONFIRMED, EXPIRED + null specialty
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        Appointment aBooked = Appointment.builder().doctorId(docId).status(AppointmentStatus.BOOKED).build();
        Appointment aConf = Appointment.builder().doctorId(UUID.randomUUID()).status(AppointmentStatus.CONFIRMED).build();
        Appointment aExp = Appointment.builder().doctorId(docId).status(AppointmentStatus.EXPIRED).build();
        when(docRepo.findAll()).thenReturn(List.of(Doctor.builder().id(docId).fullName("D").specialty("").build()));
        when(apptRepo.findAll()).thenReturn(List.of(aBooked, aConf, aExp));
        when(poRepo.findAll()).thenReturn(List.of(
                PaymentOrder.builder().doctorId(docId).amountPaise(500L).status(PaymentOrder.Status.PARTIALLY_REFUNDED).createdAt(Instant.now()).build(),
                PaymentOrder.builder().doctorId(docId).amountPaise(500L).status(PaymentOrder.Status.CREATED).createdAt(Instant.now()).build()));
        when(refRepo.findAll()).thenReturn(List.of());
        AdminDashboardService ads = new AdminDashboardService(
                docRepo, userRepo, apptRepo, slotRepo,
                mock(com.group6.healthcare.clinic.repository.HospitalRepository.class),
                poRepo, refRepo, mock(com.group6.healthcare.payment.repository.PaymentOutboxRepository.class));
        var analytics = ads.getAnalytics(6);
        assertThat(analytics.cancellationMetrics().totalAppointments()).isEqualTo(3);

        // AdminExportService: non-null from/to/status & date error
        AdminExportService aes = new AdminExportService(apptRepo, poRepo, userRepo, docRepo, slotRepo, mock(EntityManager.class));
        LocalDate d1 = LocalDate.now().minusDays(2);
        LocalDate d2 = LocalDate.now();
        assertThatThrownBy(() -> aes.validateDateRange(d2, d1)).isInstanceOf(BusinessRuleException.class);
        when(apptRepo.findByCreatedAtBetweenAndStatus(any(), any(), any(), any(Pageable.class)))
                .thenReturn(new PageImpl<>(List.of(aBooked)));
        when(poRepo.findByCreatedAtBetweenAndStatus(any(), any(), any(), any(Pageable.class)))
                .thenReturn(new PageImpl<>(List.of(PaymentOrder.builder().id(UUID.randomUUID()).status(PaymentOrder.Status.PAID).amountPaise(100L).build())));
        StringWriter sw = new StringWriter();
        aes.streamAppointmentsCsv(d1, d2, AppointmentStatus.BOOKED, sw);
        aes.streamTransactionsCsv(d1, d2, PaymentOrder.Status.PAID, sw);
        assertThat(sw.toString()).contains("Appointment ID");

        // PrescriptionService: active signed conflict, non-draft errors, regNumber hydrate
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);
        PrescriptionService rxSvc = new PrescriptionService(rxRepo, itemRepo, apptRepo, docRepo, userRepo);
        UUID rxId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        Prescription signed = Prescription.builder().id(rxId).appointmentId(apptId).patientId(UUID.randomUUID())
                .doctorId(docId).status(PrescriptionStatus.SIGNED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(Appointment.builder().id(apptId).doctorId(docId).patientId(UUID.randomUUID()).build()));
        when(rxRepo.findByAppointmentIdOrderByCreatedAtAsc(apptId)).thenReturn(List.of(signed));
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(signed));
        assertThatThrownBy(() -> rxSvc.createDraft(docUserId, new CreatePrescriptionRequest(
                apptId, "n", List.of(new PrescriptionItemDto(null, "D", "1", "OD", "1d", null, null)))))
                .isInstanceOf(ConflictException.class);
        assertThatThrownBy(() -> rxSvc.sign(docUserId, rxId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> rxSvc.delete(docUserId, rxId)).isInstanceOf(BusinessRuleException.class);
        Prescription draftRx = Prescription.builder().id(rxId).appointmentId(apptId).patientId(UUID.randomUUID())
                .doctorId(docId).status(PrescriptionStatus.DRAFT).build();
        when(rxRepo.findById(rxId)).thenReturn(Optional.of(draftRx));
        when(rxRepo.save(any())).thenReturn(draftRx);
        assertThat(rxSvc.updateDraft(docUserId, rxId, new UpdatePrescriptionRequest(
                "n", 7, "f", List.of(new PrescriptionItemDto(null, "D", "1", "OD", "1d", null, null)))).doctorLicense())
                .isEqualTo("REG-1");

        // UserNotificationService & FileStorageService edge branches
        UserNotificationService uns = new UserNotificationService(mock(UserNotificationRepository.class));
        assertThat(uns.notify(null, NotificationType.APPOINTMENT_UPDATE, "t", "m", "/", "r")).isNull();
        UserNotificationRepository unRepo = (UserNotificationRepository) ReflectionTestUtils.getField(uns, "notificationRepository");
        when(unRepo.existsByUserIdAndTypeAndReferenceId(any(), any(), any())).thenReturn(true);
        assertThat(uns.notifyOnce(UUID.randomUUID(), NotificationType.APPOINTMENT_UPDATE, "t", "m", "/", "ref")).isNull();

        FileStorageService fsLocal = new FileStorageService(tempDir.toString(), "pulsecare", mock(TriageAttachmentRepository.class), Optional.empty());
        MultipartFile brokenFile = mock(MultipartFile.class);
        when(brokenFile.isEmpty()).thenReturn(false);
        when(brokenFile.getOriginalFilename()).thenReturn("x.pdf");
        when(brokenFile.getInputStream()).thenThrow(new IOException("disk full"));
        assertThatThrownBy(() -> fsLocal.storeFile(UUID.randomUUID(), brokenFile, "LAB", null, null)).isInstanceOf(RuntimeException.class);

        // HospitalCsvLoader helper static branches
        assertThat((String) ReflectionTestUtils.invokeMethod(HospitalCsvLoader.class, "cleanOrNull", "0")).isNull();
        assertThat((String) ReflectionTestUtils.invokeMethod(HospitalCsvLoader.class, "cleanOrNull", "NA")).isNull();
        assertThat((String) ReflectionTestUtils.invokeMethod(HospitalCsvLoader.class, "cleanOrNull", "")).isNull();
        assertThat((String) ReflectionTestUtils.invokeMethod(HospitalCsvLoader.class, "truncate", "A".repeat(600), 512)).hasSize(512);
    }
}

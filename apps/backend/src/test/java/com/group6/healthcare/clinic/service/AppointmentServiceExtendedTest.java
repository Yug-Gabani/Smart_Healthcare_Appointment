package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.AppointmentResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class AppointmentServiceExtendedTest {

    private AppointmentRepository apptRepo;
    private DoctorRepository docRepo;
    private DoctorSlotRepository slotRepo;
    private TriageAssessmentRepository triageRepo;
    private UserRepository userRepo;
    private FileStorageService fileStorage;
    private RedisSlotReservationService redisHold;
    private AppointmentWindowRepository windowRepo;
    private EarlyConsultationInvitationRepository earlyInvRepo;
    private AppointmentService service;

    private UUID patientId;
    private UUID doctorUserId;
    private UUID doctorId;
    private UUID oldSlotId;
    private UUID newSlotId;
    private UUID apptId;

    @BeforeEach
    void setUp() {
        apptRepo = mock(AppointmentRepository.class);
        docRepo = mock(DoctorRepository.class);
        slotRepo = mock(DoctorSlotRepository.class);
        triageRepo = mock(TriageAssessmentRepository.class);
        userRepo = mock(UserRepository.class);
        fileStorage = mock(FileStorageService.class);
        redisHold = mock(RedisSlotReservationService.class);
        windowRepo = mock(AppointmentWindowRepository.class);
        earlyInvRepo = mock(EarlyConsultationInvitationRepository.class);

        service = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fileStorage);
        ReflectionTestUtils.setField(service, "redisSlotReservationService", redisHold);
        ReflectionTestUtils.setField(service, "appointmentWindowRepository", windowRepo);
        ReflectionTestUtils.setField(service, "earlyConsultationInvitationRepository", earlyInvRepo);
        ReflectionTestUtils.setField(service, "bookingProperties", new BookingProperties());

        patientId = UUID.randomUUID();
        doctorUserId = UUID.randomUUID();
        doctorId = UUID.randomUUID();
        oldSlotId = UUID.randomUUID();
        newSlotId = UUID.randomUUID();
        apptId = UUID.randomUUID();

        when(fileStorage.getAttachmentsForAppointment(any())).thenReturn(List.of());
        when(apptRepo.save(any())).thenAnswer(inv -> {
            Appointment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(UUID.randomUUID());
            return a;
        });
        when(slotRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void rescheduleSuccessAndAllValidationGuards() {
        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).fullName("Dr. Shah").specialty("Cardiology").build();
        User pat = User.builder().id(patientId).fullName("Patient").build();
        DoctorSlot oldSlot = DoctorSlot.builder().id(oldSlotId).doctorId(doctorId).slotAt(OffsetDateTime.now().plusDays(1)).booked(true).build();
        DoctorSlot newSlot = DoctorSlot.builder().id(newSlotId).doctorId(doctorId).slotAt(OffsetDateTime.now().plusDays(2)).booked(false).build();
        Appointment appt = Appointment.builder()
                .id(apptId).patientId(patientId).doctorId(doctorId).slotId(oldSlotId)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE)
                .rescheduleCount(0).build();

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findForUpdate(oldSlotId)).thenReturn(Optional.of(oldSlot));
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(newSlot));
        when(redisHold.isSlotAvailableForPatient(newSlotId, patientId)).thenReturn(true);
        when(docRepo.findById(doctorId)).thenReturn(Optional.of(doc));
        when(userRepo.findById(patientId)).thenReturn(Optional.of(pat));

        AppointmentResponse res = service.reschedule(patientId, apptId, newSlotId);
        assertThat(res.slotId()).isEqualTo(newSlotId);
        assertThat(res.status()).isEqualTo(AppointmentStatus.BOOKED);
        assertThat(res.rescheduleCount()).isEqualTo(1);
        assertThat(appt.getLastRescheduledAt()).isNotNull();
        assertThat(res.notes()).isEqualTo("[RESCHEDULED #1 by patient]");
        assertThat(oldSlot.isBooked()).isFalse();
        assertThat(newSlot.isBooked()).isTrue();
        verify(redisHold).releaseHold(newSlotId, patientId);

        // Guard checks
        assertThatThrownBy(() -> service.reschedule(UUID.randomUUID(), apptId, oldSlotId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(BusinessRuleException.class); // same slot

        appt.setStatus(AppointmentStatus.CANCELLED);
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, oldSlotId)).isInstanceOf(BusinessRuleException.class);

        appt.setStatus(AppointmentStatus.BOOKED);
        appt.setSlotId(oldSlotId);
        oldSlot.setSlotAt(OffsetDateTime.now().minusHours(1));
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(BusinessRuleException.class);

        oldSlot.setSlotAt(OffsetDateTime.now().plusDays(1));
        newSlot.setDoctorId(UUID.randomUUID());
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(BusinessRuleException.class);

        newSlot.setDoctorId(doctorId);
        newSlot.setBooked(true);
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(ConflictException.class);

        newSlot.setBooked(false);
        newSlot.setSlotAt(OffsetDateTime.now().minusMinutes(5));
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(BusinessRuleException.class);

        newSlot.setSlotAt(OffsetDateTime.now().plusDays(2));
        when(redisHold.isSlotAvailableForPatient(newSlotId, patientId)).thenReturn(false);
        when(redisHold.getHoldMetadata(newSlotId, patientId)).thenReturn(new RedisSlotReservationService.HoldMetadata(true, false, 120));
        assertThatThrownBy(() -> service.reschedule(patientId, apptId, newSlotId)).isInstanceOf(ConflictException.class);
    }

    @Test
    void bookFollowUpCancelGetHydrateAndLifecycleScheduler() {
        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).fullName("Dr. Shah").specialty("Cardiology").build();
        DoctorSlot slot = DoctorSlot.builder().id(newSlotId).doctorId(doctorId).slotAt(OffsetDateTime.now().plusDays(3)).booked(false).build();
        Appointment completed = Appointment.builder()
                .id(apptId).patientId(patientId).doctorId(doctorId).slotId(oldSlotId)
                .status(AppointmentStatus.COMPLETED).urgency(Urgency.URGENT).chiefComplaint("Chest pain").build();

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(completed));
        when(docRepo.findById(doctorId)).thenReturn(Optional.of(doc));
        when(slotRepo.findForUpdate(newSlotId)).thenReturn(Optional.of(slot));
        when(redisHold.isSlotAvailableForPatient(newSlotId, patientId)).thenReturn(true);

        AppointmentResponse followUp = service.bookFollowUp(patientId, apptId, newSlotId, ConsultationType.IN_PERSON);
        assertThat(followUp.parentAppointmentId()).isEqualTo(apptId);
        assertThat(followUp.chiefComplaint()).startsWith("Follow-up — ");
        assertThat(slot.isBooked()).isTrue();
        verify(redisHold).releaseHold(newSlotId, patientId);

        assertThatThrownBy(() -> service.bookFollowUp(UUID.randomUUID(), apptId, newSlotId, ConsultationType.VIDEO))
                .isInstanceOf(BusinessRuleException.class);

        completed.setStatus(AppointmentStatus.BOOKED);
        assertThatThrownBy(() -> service.bookFollowUp(patientId, apptId, newSlotId, ConsultationType.VIDEO))
                .isInstanceOf(BusinessRuleException.class);

        // Cancel without RefundService + window seat release
        UUID winId = UUID.randomUUID();
        AppointmentWindow win = AppointmentWindow.builder().id(winId).capacity(2).bookedCount(2).status(AppointmentWindowStatus.FULL).build();
        completed.setAppointmentWindowId(winId);
        DoctorSlot cancelSlot = DoctorSlot.builder().id(oldSlotId).booked(true).slotAt(OffsetDateTime.now().plusDays(1)).build();
        when(slotRepo.findById(oldSlotId)).thenReturn(Optional.of(cancelSlot));
        when(windowRepo.findForUpdate(winId)).thenReturn(Optional.of(win));
        AppointmentResponse cancelled = service.cancel(patientId, apptId);
        assertThat(cancelled.status()).isEqualTo(AppointmentStatus.CANCELLED);
        assertThat(completed.getQueueStatus()).isEqualTo(QueueStatus.CANCELLED);
        assertThat(completed.isEligibleForWaitingRoom()).isFalse();
        assertThat(cancelSlot.isBooked()).isFalse();
        assertThat(win.getBookedCount()).isEqualTo(1);
        assertThat(win.getStatus()).isEqualTo(AppointmentWindowStatus.OPEN);

        assertThatThrownBy(() -> service.cancel(patientId, apptId)).isInstanceOf(BusinessRuleException.class);

        // get() auto-expire + listForPatient + listForDoctor + hydrateList
        Appointment pastBooked = Appointment.builder()
                .id(UUID.randomUUID()).patientId(patientId).doctorId(doctorId).slotId(oldSlotId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED)
                .earlyInvitationStatus(EarlyInvitationStatus.PENDING).build();
        DoctorSlot pastSlot = DoctorSlot.builder().id(oldSlotId).slotAt(OffsetDateTime.now().minusMinutes(60)).build();
        when(apptRepo.findById(pastBooked.getId())).thenReturn(Optional.of(pastBooked));
        when(slotRepo.findById(oldSlotId)).thenReturn(Optional.of(pastSlot));
        when(earlyInvRepo.findByAppointmentIdAndStatus(pastBooked.getId(), EarlyInvitationStatus.PENDING))
                .thenReturn(Optional.of(EarlyConsultationInvitation.builder().id(UUID.randomUUID()).build()));

        AppointmentResponse expiredGet = service.get(pastBooked.getId(), patientId);
        assertThat(expiredGet.status()).isEqualTo(AppointmentStatus.EXPIRED);

        assertThatThrownBy(() -> service.get(pastBooked.getId(), UUID.randomUUID())).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.get(UUID.randomUUID(), patientId)).isInstanceOf(ResourceNotFoundException.class);

        pastBooked.setStatus(AppointmentStatus.BOOKED);
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patientId)).thenReturn(List.of(pastBooked));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findAllById(any())).thenReturn(List.of(pastSlot));
        when(userRepo.findAllById(any())).thenReturn(List.of(User.builder().id(patientId).fullName("P").build()));
        assertThat(service.listForPatient(patientId)).hasSize(1);
        assertThat(service.hydrateList(List.of())).isEmpty();

        when(docRepo.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findByDoctorIdAndStatusInOrderByCreatedAtDesc(any(), any())).thenReturn(List.of(pastBooked));
        assertThat(service.listForDoctor(doctorUserId)).hasSize(1);
        assertThat(service.listForDoctor(doctorUserId, AppointmentService.DoctorQueueScope.PAST)).hasSize(1);
        assertThat(service.listForDoctor(doctorUserId, AppointmentService.DoctorQueueScope.ALL)).hasSize(1);

        // AppointmentLifecycleScheduler
        EarlyInvitationService earlyMock = mock(EarlyInvitationService.class);
        AppointmentLifecycleScheduler scheduler = new AppointmentLifecycleScheduler(apptRepo, earlyMock);
        ReflectionTestUtils.setField(scheduler, "bookingProperties", new BookingProperties());
        Appointment checkInAppt = Appointment.builder().queueStatus(QueueStatus.SCHEDULED).build();
        Appointment staleAppt = Appointment.builder().status(AppointmentStatus.BOOKED).build();
        when(apptRepo.findQueueStatusBefore(eq(QueueStatus.SCHEDULED), any())).thenReturn(List.of(checkInAppt));
        when(apptRepo.findLiveAppointmentsPastCutoff(any())).thenReturn(List.of(staleAppt));
        scheduler.sweepElapsedAppointments();
        assertThat(checkInAppt.getQueueStatus()).isEqualTo(QueueStatus.CHECK_IN_OPEN);
        assertThat(staleAppt.getStatus()).isEqualTo(AppointmentStatus.EXPIRED);
        verify(earlyMock).expire();
    }
}

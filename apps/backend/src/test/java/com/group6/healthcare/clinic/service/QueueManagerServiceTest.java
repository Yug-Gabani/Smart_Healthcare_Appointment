package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.QueueActionResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.QueueAuditEvent;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.QueueAuditEventRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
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
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class QueueManagerServiceTest {

    private AppointmentRepository appointments;
    private DoctorRepository doctors;
    private QueueAuditEventRepository audits;
    private UserNotificationService notifications;
    private UserRepository users;
    private QueueEmailService queueEmailService;
    private QueueManagerService service;

    private UUID patientId;
    private UUID doctorUserId;
    private UUID doctorId;
    private UUID apptId;

    @BeforeEach
    void setUp() {
        appointments = mock(AppointmentRepository.class);
        doctors = mock(DoctorRepository.class);
        audits = mock(QueueAuditEventRepository.class);
        notifications = mock(UserNotificationService.class);
        users = mock(UserRepository.class);
        queueEmailService = mock(QueueEmailService.class);
        BookingProperties props = new BookingProperties();
        service = new QueueManagerService(appointments, doctors, audits, props);
        ReflectionTestUtils.setField(service, "notifications", notifications);
        ReflectionTestUtils.setField(service, "users", users);
        ReflectionTestUtils.setField(service, "queueEmailService", queueEmailService);

        patientId = UUID.randomUUID();
        doctorUserId = UUID.randomUUID();
        doctorId = UUID.randomUUID();
        apptId = UUID.randomUUID();

        when(appointments.save(any(Appointment.class))).thenAnswer(inv -> inv.getArgument(0));
        when(audits.save(any(QueueAuditEvent.class))).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void checkInClaimReleaseAndActiveQueueLifecycle() {
        Appointment appt = Appointment.builder()
                .id(apptId).patientId(patientId).doctorId(doctorId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED)
                .checkInOpenAt(OffsetDateTime.now().minusMinutes(5))
                .originalWindowEnd(OffsetDateTime.now().plusMinutes(45))
                .build();
        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).build();
        User patient = User.builder().id(patientId).email("p@example.com").fullName("Patient").build();

        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(appt));
        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));
        when(users.findById(patientId)).thenReturn(Optional.of(patient));

        QueueActionResponse checkedIn = service.checkIn(patientId, apptId);
        assertThat(checkedIn.queueStatus()).isEqualTo(QueueStatus.WAITING);
        assertThat(appt.isEligibleForWaitingRoom()).isTrue();

        QueueActionResponse claimed = service.claim(doctorUserId, apptId);
        assertThat(claimed.queueStatus()).isEqualTo(QueueStatus.DOCTOR_READY);
        verify(notifications).notify(any(), any(), any(), any(), any(), any());
        verify(queueEmailService).sendQueueAlertEmail(any(), any(), any(), any(), any(), any());

        QueueActionResponse released = service.release(doctorUserId, apptId);
        assertThat(released.queueStatus()).isEqualTo(QueueStatus.WAITING);

        // Named doctor path in claim email
        doc.setFullName("Ananya Roy");
        service.claim(doctorUserId, apptId);
        service.release(doctorUserId, apptId);
        doc.setFullName(" ");
        service.claim(doctorUserId, apptId);
        service.release(doctorUserId, apptId);
        doc.setFullName(null);

        Appointment cancelled = Appointment.builder().id(UUID.randomUUID()).status(AppointmentStatus.CANCELLED).build();
        when(appointments.findByDoctorIdAndQueueStatusInOrderByClinicalPriorityDescCheckedInAtAsc(any(), any()))
                .thenReturn(List.of(appt, cancelled));
        assertThat(service.active(doctorUserId)).containsExactly(appt);
    }

    @Test
    void checkInWindowGuardsOwnershipAndInvalidStateThrows() {
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.checkIn(patientId, apptId)).isInstanceOf(ResourceNotFoundException.class);

        Appointment wrongPatient = Appointment.builder().id(apptId).patientId(UUID.randomUUID()).status(AppointmentStatus.BOOKED).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(wrongPatient));
        assertThatThrownBy(() -> service.checkIn(patientId, apptId)).isInstanceOf(BusinessRuleException.class);

        for (AppointmentStatus bad : List.of(AppointmentStatus.CANCELLED, AppointmentStatus.COMPLETED, AppointmentStatus.NO_SHOW, AppointmentStatus.EXPIRED)) {
            Appointment term = Appointment.builder().id(apptId).patientId(patientId).status(bad).build();
            when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(term));
            assertThatThrownBy(() -> service.checkIn(patientId, apptId)).isInstanceOf(BusinessRuleException.class);
        }

        Appointment tooEarly = Appointment.builder()
                .id(apptId).patientId(patientId).status(AppointmentStatus.BOOKED)
                .checkInOpenAt(OffsetDateTime.now().plusHours(2)).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(tooEarly));
        assertThatThrownBy(() -> service.checkIn(patientId, apptId)).isInstanceOf(BusinessRuleException.class);

        Appointment tooLate = Appointment.builder()
                .id(apptId).patientId(patientId).status(AppointmentStatus.BOOKED)
                .originalWindowStart(OffsetDateTime.now().minusHours(3)).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(tooLate));
        assertThatThrownBy(() -> service.checkIn(patientId, apptId)).isInstanceOf(BusinessRuleException.class);

        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.active(doctorUserId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.claim(doctorUserId, apptId)).isInstanceOf(BusinessRuleException.class);

        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).build();
        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));
        Appointment otherDocAppt = Appointment.builder().id(apptId).doctorId(UUID.randomUUID()).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(otherDocAppt));
        assertThatThrownBy(() -> service.claim(doctorUserId, apptId)).isInstanceOf(BusinessRuleException.class);

        Appointment notWaiting = Appointment.builder().id(apptId).doctorId(doctorId).eligibleForWaitingRoom(false).queueStatus(QueueStatus.SCHEDULED).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(notWaiting));
        assertThatThrownBy(() -> service.claim(doctorUserId, apptId)).isInstanceOf(ConflictException.class);
        assertThatThrownBy(() -> service.release(doctorUserId, apptId)).isInstanceOf(BusinessRuleException.class);
    }
}


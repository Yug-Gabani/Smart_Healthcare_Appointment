package com.group6.healthcare.clinic.service;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.controller.EarlyInvitationController;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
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

class EarlyInvitationServiceTest {

    private AppointmentRepository appointments;
    private DoctorRepository doctors;
    private EarlyConsultationInvitationRepository invitations;
    private UserNotificationService notifications;
    private UserRepository users;
    private QueueEmailService queueEmailService;
    private EarlyInvitationService service;

    private UUID patientId;
    private UUID doctorUserId;
    private UUID doctorId;
    private UUID apptId;

    @BeforeEach
    void setUp() {
        appointments = mock(AppointmentRepository.class);
        doctors = mock(DoctorRepository.class);
        invitations = mock(EarlyConsultationInvitationRepository.class);
        notifications = mock(UserNotificationService.class);
        users = mock(UserRepository.class);
        queueEmailService = mock(QueueEmailService.class);
        service = new EarlyInvitationService(appointments, doctors, invitations, new BookingProperties());
        ReflectionTestUtils.setField(service, "notifications", notifications);
        ReflectionTestUtils.setField(service, "users", users);
        ReflectionTestUtils.setField(service, "queueEmailService", queueEmailService);

        patientId = UUID.randomUUID();
        doctorUserId = UUID.randomUUID();
        doctorId = UUID.randomUUID();
        apptId = UUID.randomUUID();

        when(invitations.save(any())).thenAnswer(inv -> {
            EarlyConsultationInvitation e = inv.getArgument(0);
            if (e.getId() == null) e.setId(UUID.randomUUID());
            return e;
        });
        when(appointments.save(any())).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void sendAcceptDeclineAndExpireLifecycle() {
        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).build();
        Appointment appt = Appointment.builder()
                .id(apptId).doctorId(doctorId).patientId(patientId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED).build();
        User patient = User.builder().id(patientId).email("p@example.com").fullName("Pat").build();

        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(appt));
        when(invitations.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        when(users.findById(patientId)).thenReturn(Optional.of(patient));

        EarlyConsultationInvitation sent = service.send(doctorUserId, new EarlyInvitationRequest(apptId));
        assertThat(sent.getStatus()).isEqualTo(EarlyInvitationStatus.PENDING);
        verify(notifications).notifyOnce(any(), any(), any(), any(), any(), any());
        verify(queueEmailService).sendQueueAlertEmail(any(), any(), any(), any(), any(), any());

        // Exercise doctor fullName, specialty, blank specialty, and originalWindowStart formatting paths
        UUID apptRichId = UUID.randomUUID();
        Doctor richDoc = Doctor.builder().id(doctorId).userId(doctorUserId).fullName("Ananya Roy").specialty("Cardiology").build();
        Appointment richAppt = Appointment.builder()
                .id(apptRichId).doctorId(doctorId).patientId(patientId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED)
                .originalWindowStart(OffsetDateTime.now().plusHours(2)).build();
        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(richDoc));
        when(appointments.findForUpdate(apptRichId)).thenReturn(Optional.of(richAppt));
        when(invitations.findByAppointmentIdAndStatus(apptRichId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        service.send(doctorUserId, new EarlyInvitationRequest(apptRichId));

        richDoc.setSpecialty(" ");
        UUID apptNoSpecId = UUID.randomUUID();
        Appointment apptNoSpec = Appointment.builder()
                .id(apptNoSpecId).doctorId(doctorId).patientId(patientId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED).build();
        when(appointments.findForUpdate(apptNoSpecId)).thenReturn(Optional.of(apptNoSpec));
        when(invitations.findByAppointmentIdAndStatus(apptNoSpecId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        service.send(doctorUserId, new EarlyInvitationRequest(apptNoSpecId));

        richDoc.setFullName(" ");
        UUID apptBlankNameId = UUID.randomUUID();
        Appointment apptBlankName = Appointment.builder()
                .id(apptBlankNameId).doctorId(doctorId).patientId(patientId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED).build();
        when(appointments.findForUpdate(apptBlankNameId)).thenReturn(Optional.of(apptBlankName));
        when(invitations.findByAppointmentIdAndStatus(apptBlankNameId, EarlyInvitationStatus.PENDING)).thenReturn(Optional.empty());
        service.send(doctorUserId, new EarlyInvitationRequest(apptBlankNameId));

        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));

        when(invitations.findByPatientIdAndStatusOrderBySentAtDesc(patientId, EarlyInvitationStatus.PENDING))
                .thenReturn(List.of(sent));
        assertThat(service.listPendingForPatient(patientId)).hasSize(1);

        when(invitations.findForUpdate(sent.getId())).thenReturn(Optional.of(sent));
        EarlyConsultationInvitation accepted = service.respond(patientId, sent.getId(), true);
        assertThat(accepted.getStatus()).isEqualTo(EarlyInvitationStatus.ACCEPTED);
        assertThat(appt.getQueueStatus()).isEqualTo(QueueStatus.WAITING);
        assertThat(appt.isEligibleForWaitingRoom()).isTrue();

        sent.setStatus(EarlyInvitationStatus.PENDING);
        EarlyConsultationInvitation declined = service.respond(patientId, sent.getId(), false);
        assertThat(declined.getStatus()).isEqualTo(EarlyInvitationStatus.DECLINED);

        EarlyConsultationInvitation stale = EarlyConsultationInvitation.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).status(EarlyInvitationStatus.PENDING)
                .expiresAt(OffsetDateTime.now().minusMinutes(10)).build();
        appt.setEarlyInvitationStatus(EarlyInvitationStatus.PENDING);
        when(invitations.findByStatusAndExpiresAtBefore(any(), any())).thenReturn(List.of(stale));
        when(appointments.findById(apptId)).thenReturn(Optional.of(appt));
        assertThat(service.expire()).isEqualTo(1);
        assertThat(stale.getStatus()).isEqualTo(EarlyInvitationStatus.EXPIRED);
        assertThat(appt.getEarlyInvitationStatus()).isEqualTo(EarlyInvitationStatus.EXPIRED);
    }

    @Test
    void validationErrorsAndControllerDelegation() {
        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(BusinessRuleException.class);

        Doctor doc = Doctor.builder().id(doctorId).userId(doctorUserId).build();
        when(doctors.findByUserId(doctorUserId)).thenReturn(Optional.of(doc));
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(ResourceNotFoundException.class);

        Appointment otherDoc = Appointment.builder().id(apptId).doctorId(UUID.randomUUID()).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(otherDoc));
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(BusinessRuleException.class);

        Appointment cancelled = Appointment.builder().id(apptId).doctorId(doctorId).status(AppointmentStatus.CANCELLED).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(cancelled));
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(BusinessRuleException.class);

        Appointment waiting = Appointment.builder().id(apptId).doctorId(doctorId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.WAITING).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(waiting));
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(ConflictException.class);

        Appointment eligible = Appointment.builder().id(apptId).doctorId(doctorId)
                .status(AppointmentStatus.BOOKED).queueStatus(QueueStatus.SCHEDULED).build();
        when(appointments.findForUpdate(apptId)).thenReturn(Optional.of(eligible));
        when(invitations.findByAppointmentIdAndStatus(apptId, EarlyInvitationStatus.PENDING))
                .thenReturn(Optional.of(EarlyConsultationInvitation.builder().build()));
        assertThatThrownBy(() -> service.send(doctorUserId, new EarlyInvitationRequest(apptId)))
                .isInstanceOf(ConflictException.class);

        UUID invId = UUID.randomUUID();
        when(invitations.findForUpdate(invId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.respond(patientId, invId, true)).isInstanceOf(ResourceNotFoundException.class);

        EarlyConsultationInvitation wrongPatient = EarlyConsultationInvitation.builder()
                .id(invId).patientId(UUID.randomUUID()).status(EarlyInvitationStatus.PENDING).build();
        when(invitations.findForUpdate(invId)).thenReturn(Optional.of(wrongPatient));
        assertThatThrownBy(() -> service.respond(patientId, invId, true)).isInstanceOf(BusinessRuleException.class);

        EarlyConsultationInvitation notPending = EarlyConsultationInvitation.builder()
                .id(invId).patientId(patientId).status(EarlyInvitationStatus.DECLINED).build();
        when(invitations.findForUpdate(invId)).thenReturn(Optional.of(notPending));
        assertThatThrownBy(() -> service.respond(patientId, invId, true)).isInstanceOf(ConflictException.class);

        EarlyConsultationInvitation expired = EarlyConsultationInvitation.builder()
                .id(invId).patientId(patientId).status(EarlyInvitationStatus.PENDING)
                .expiresAt(OffsetDateTime.now().minusMinutes(1)).build();
        when(invitations.findForUpdate(invId)).thenReturn(Optional.of(expired));
        assertThatThrownBy(() -> service.respond(patientId, invId, true)).isInstanceOf(ConflictException.class);

        // Controller delegation
        EarlyInvitationService mockSvc = mock(EarlyInvitationService.class);
        EarlyInvitationController ctrl = new EarlyInvitationController(mockSvc);
        AppUserPrincipal p = mock(AppUserPrincipal.class);
        when(p.getId()).thenReturn(patientId);
        ctrl.listMine(p);
        ctrl.send(p, new EarlyInvitationRequest(apptId));
        ctrl.accept(p, invId);
        ctrl.decline(p, invId);
    }
}


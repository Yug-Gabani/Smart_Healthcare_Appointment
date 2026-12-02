package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.entity.*;
import com.group6.healthcare.clinic.repository.*;
import com.group6.healthcare.clinic.dto.EarlyInvitationRequest;
import com.group6.healthcare.common.exception.*;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.repository.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.*;

@Service
public class EarlyInvitationService {
    private final AppointmentRepository appointments;
    private final DoctorRepository doctors;
    private final EarlyConsultationInvitationRepository invitations;
    private final BookingProperties properties;
    @Autowired(required = false)
    private UserNotificationService notifications;
    @Autowired(required = false)
    private UserRepository users;
    @Autowired(required = false)
    private QueueEmailService queueEmailService;

    public EarlyInvitationService(AppointmentRepository a, DoctorRepository d, EarlyConsultationInvitationRepository i,
            BookingProperties p) {
        appointments = a;
        doctors = d;
        invitations = i;
        properties = p;
    }

    @Transactional
    public EarlyConsultationInvitation send(UUID doctorUserId, EarlyInvitationRequest request) {
        var doctor = doctors.findByUserId(doctorUserId)
                .orElseThrow(() -> new BusinessRuleException("Doctor profile not found"));
        var a = appointments.findForUpdate(request.appointmentId())
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", request.appointmentId()));
        if (!doctor.getId().equals(a.getDoctorId()))
            throw new BusinessRuleException("Appointment belongs to a different doctor");
        if (a.getStatus() == AppointmentStatus.CANCELLED || a.getStatus() == AppointmentStatus.COMPLETED
                || a.getStatus() == AppointmentStatus.NO_SHOW || a.getStatus() == AppointmentStatus.EXPIRED)
            throw new BusinessRuleException("Appointment is not eligible");
        if (a.getQueueStatus() == QueueStatus.WAITING || a.getQueueStatus() == QueueStatus.CLAIMED
                || a.getQueueStatus() == QueueStatus.DOCTOR_READY || a.getQueueStatus() == QueueStatus.IN_PROGRESS)
            throw new ConflictException("Patient is already in the active queue or consultation");
        if (invitations.findByAppointmentIdAndStatus(a.getId(), EarlyInvitationStatus.PENDING).isPresent())
            throw new ConflictException("An invitation is already pending");
        var now = OffsetDateTime.now();
        var i = EarlyConsultationInvitation.builder().appointmentId(a.getId()).doctorId(a.getDoctorId())
                .patientId(a.getPatientId()).createdByUserId(doctorUserId).status(EarlyInvitationStatus.PENDING)
                .sentAt(now).expiresAt(now.plusMinutes(properties.getEarlyInvitationExpiryMinutes())).build();
        i = invitations.save(i);
        a.setEarlyInvitationStatus(EarlyInvitationStatus.PENDING);
        appointments.save(a);
        if (notifications != null)
            notifications.notifyOnce(a.getPatientId(), NotificationType.EARLY_CONSULTATION_INVITATION,
                    "Earlier consultation available",
                    "Your doctor offered an earlier consultation. Open PulseCare to respond.", "/appointments",
                    i.getId().toString());
        if (queueEmailService != null && users != null) {
            String docDisplay = formatDoctorDisplay(doctor);
            String windowInfo = a.getOriginalWindowStart() != null
                    ? "\nOriginal Window: " + a.getOriginalWindowStart()
                            .atZoneSameInstant(ZoneId.of("Asia/Kolkata"))
                            .format(DateTimeFormatter.ofPattern("dd MMM yyyy, hh:mm a 'IST'"))
                    : "";
            String bodyCopy = String.format(
                    "%s is ready to see you earlier than scheduled.\n"
                            + "Offer Validity: Expires in %d minutes%s\n"
                            + "Accept now to jump straight into active waiting-room check-in, or decline to keep your original consultation time.",
                    docDisplay, properties.getEarlyInvitationExpiryMinutes(), windowInfo);
            users.findById(a.getPatientId()).ifPresent(patient -> queueEmailService.sendQueueAlertEmail(
                    patient,
                    "PulseCare: Earlier Consultation Slot with " + docDisplay,
                    "Good news — your doctor can see you earlier!",
                    bodyCopy,
                    "/appointments",
                    "Respond in My Consultations"));
        }
        return i;
    }

    private static String formatDoctorDisplay(Doctor doctor) {
        if (doctor.getFullName() == null || doctor.getFullName().isBlank()) {
            return "Your Doctor";
        }
        String base = "Dr. " + doctor.getFullName().trim();
        return (doctor.getSpecialty() != null && !doctor.getSpecialty().isBlank())
                ? base + " (" + doctor.getSpecialty().trim() + ")"
                : base;
    }

    @Transactional(readOnly = true)
    public List<EarlyConsultationInvitation> listPendingForPatient(UUID patientId) {
        return invitations.findByPatientIdAndStatusOrderBySentAtDesc(patientId, EarlyInvitationStatus.PENDING);
    }

    @Transactional
    public EarlyConsultationInvitation respond(UUID patientId, UUID id, boolean accept) {
        var i = invitations.findForUpdate(id).orElseThrow(() -> new ResourceNotFoundException("Invitation", id));
        if (!i.getPatientId().equals(patientId))
            throw new BusinessRuleException("Invitation belongs to a different patient");
        if (i.getStatus() != EarlyInvitationStatus.PENDING)
            throw new ConflictException("Invitation is no longer active");
        if (i.getExpiresAt().isBefore(OffsetDateTime.now())) {
            i.setStatus(EarlyInvitationStatus.EXPIRED);
            invitations.save(i);
            throw new ConflictException("Invitation has expired");
        }
        var a = appointments.findForUpdate(i.getAppointmentId())
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", i.getAppointmentId()));
        i.setStatus(accept ? EarlyInvitationStatus.ACCEPTED : EarlyInvitationStatus.DECLINED);
        i.setRespondedAt(OffsetDateTime.now());
        a.setEarlyInvitationStatus(i.getStatus());
        if (accept) {
            a.setEligibleForWaitingRoom(true);
            a.setCheckedInAt(OffsetDateTime.now());
            a.setQueueStatus(QueueStatus.WAITING);
        }
        appointments.save(a);
        return invitations.save(i);
    }

    @Transactional
    public int expire() {
        var rows = invitations.findByStatusAndExpiresAtBefore(EarlyInvitationStatus.PENDING, OffsetDateTime.now());
        for (var i : rows) {
            i.setStatus(EarlyInvitationStatus.EXPIRED);
            var a = appointments.findById(i.getAppointmentId()).orElse(null);
            if (a != null && a.getEarlyInvitationStatus() == EarlyInvitationStatus.PENDING) {
                a.setEarlyInvitationStatus(EarlyInvitationStatus.EXPIRED);
                appointments.save(a);
            }
        }
        invitations.saveAll(rows);
        return rows.size();
    }
}

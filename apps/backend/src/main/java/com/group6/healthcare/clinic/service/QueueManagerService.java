package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.QueueActionResponse;
import com.group6.healthcare.clinic.entity.*;
import com.group6.healthcare.clinic.repository.*;
import com.group6.healthcare.common.exception.*;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.repository.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.OffsetDateTime;
import java.util.*;

@Service
public class QueueManagerService {
    private final AppointmentRepository appointments;
    private final DoctorRepository doctors;
    private final QueueAuditEventRepository audits;
    private final com.group6.healthcare.clinic.config.BookingProperties properties;
    @Autowired(required = false)
    private UserNotificationService notifications;
    @Autowired(required = false)
    private UserRepository users;
    @Autowired(required = false)
    private QueueEmailService queueEmailService;

    public QueueManagerService(AppointmentRepository appointments, DoctorRepository doctors,
            QueueAuditEventRepository audits, com.group6.healthcare.clinic.config.BookingProperties properties) {
        this.appointments = appointments;
        this.doctors = doctors;
        this.audits = audits;
        this.properties = properties;
    }

    private record OwnedContext(Doctor doctor, Appointment appointment) {}

    private OwnedContext owned(UUID doctorUserId, UUID id) {
        var d = doctors.findByUserId(doctorUserId)
                .orElseThrow(() -> new BusinessRuleException("Doctor profile not found"));
        var a = appointments.findForUpdate(id).orElseThrow(() -> new ResourceNotFoundException("Appointment", id));
        if (!d.getId().equals(a.getDoctorId()))
            throw new BusinessRuleException("Appointment belongs to a different doctor");
        return new OwnedContext(d, a);
    }

    @Transactional
    public QueueActionResponse checkIn(UUID patientId, UUID id) {
        var a = appointments.findForUpdate(id).orElseThrow(() -> new ResourceNotFoundException("Appointment", id));
        if (!a.getPatientId().equals(patientId))
            throw new BusinessRuleException("Appointment belongs to a different patient");
        if (a.getStatus() == AppointmentStatus.CANCELLED || a.getStatus() == AppointmentStatus.COMPLETED
                || a.getStatus() == AppointmentStatus.NO_SHOW || a.getStatus() == AppointmentStatus.EXPIRED)
            throw new BusinessRuleException("Appointment is not eligible for check-in");
        var now = OffsetDateTime.now();
        var open = a.getCheckInOpenAt() == null || !now.isBefore(a.getCheckInOpenAt());
        var windowEnd = a.getOriginalWindowEnd() != null
                ? a.getOriginalWindowEnd()
                : (a.getOriginalWindowStart() != null
                        ? a.getOriginalWindowStart().plusMinutes(Math.max(60, properties.getCheckInCloseMinutesAfterWindowStart()))
                        : null);
        var close = windowEnd == null || now.isBefore(windowEnd);
        if (!open && !a.isEligibleForWaitingRoom())
            throw new BusinessRuleException("Check-in is not open yet");
        if (!close && !a.isEligibleForWaitingRoom())
            throw new BusinessRuleException("The check-in window has ended");
        a.setCheckedInAt(now);
        a.setEligibleForWaitingRoom(true);
        a.setQueueStatus(QueueStatus.WAITING);
        appointments.save(a);
        audit(a, null, QueueStatus.WAITING, "PATIENT_CHECKED_IN", patientId);
        return new QueueActionResponse(id, a.getQueueStatus(), a.getCheckedInAt(), a.getJoinDeadline(),
                "You are checked in and waiting for the doctor.");
    }

    @Transactional
    public QueueActionResponse claim(UUID doctorUserId, UUID id) {
        var ctx = owned(doctorUserId, id);
        var doc = ctx.doctor();
        var a = ctx.appointment();
        if (!a.isEligibleForWaitingRoom() || a.getQueueStatus() != QueueStatus.WAITING)
            throw new ConflictException("Appointment is not waiting in the active queue");
        var now = OffsetDateTime.now();
        a.setQueueStatus(QueueStatus.DOCTOR_READY);
        a.setClaimedAt(now);
        a.setClaimedByUserId(doctorUserId);
        a.setJoinDeadline(now.plusMinutes(properties.getDoctorClaimTimeoutMinutes()));
        appointments.save(a);
        audit(a, QueueStatus.WAITING, QueueStatus.DOCTOR_READY, "DOCTOR_CLAIMED", doctorUserId);
        if (notifications != null)
            notifications.notify(a.getPatientId(), NotificationType.CALL_INVITATION, "Your consultation is ready",
                    "Your doctor is ready. Open PulseCare to join.", "/consultation/" + id,
                    id + ":DOCTOR_READY:" + now.toEpochSecond());
        if (queueEmailService != null && users != null) {
            String docName = (doc.getFullName() != null && !doc.getFullName().isBlank())
                    ? "Dr. " + doc.getFullName().trim() : "Your doctor";
            String bodyCopy = String.format(
                    "%s has called you from the waiting queue and is ready to start your consultation.\n"
                            + "Join Window: Please join within %d minutes to keep your turn active.",
                    docName, properties.getDoctorClaimTimeoutMinutes());
            users.findById(a.getPatientId()).ifPresent(patient -> queueEmailService.sendQueueAlertEmail(
                    patient,
                    "PulseCare: " + docName + " Is Ready to See You",
                    "Your consultation room is open now",
                    bodyCopy,
                    "/consultation/" + id,
                    "Join Consultation"));
        }
        return new QueueActionResponse(id, a.getQueueStatus(), a.getCheckedInAt(), a.getJoinDeadline(),
                "Patient has been called.");
    }

    @Transactional
    public QueueActionResponse release(UUID doctorUserId, UUID id) {
        var a = owned(doctorUserId, id).appointment();
        if (a.getQueueStatus() != QueueStatus.DOCTOR_READY && a.getQueueStatus() != QueueStatus.CLAIMED)
            throw new BusinessRuleException("Appointment is not claimed");
        a.setQueueStatus(QueueStatus.WAITING);
        a.setClaimedAt(null);
        a.setClaimedByUserId(null);
        a.setJoinDeadline(null);
        appointments.save(a);
        audit(a, QueueStatus.DOCTOR_READY, QueueStatus.WAITING, "DOCTOR_RELEASED", doctorUserId);
        return new QueueActionResponse(id, a.getQueueStatus(), a.getCheckedInAt(), null,
                "Patient returned to the waiting room.");
    }

    @Transactional(readOnly = true)
    public List<Appointment> active(UUID doctorUserId) {
        var d = doctors.findByUserId(doctorUserId)
                .orElseThrow(() -> new BusinessRuleException("Doctor profile not found"));
        return appointments.findByDoctorIdAndQueueStatusInOrderByClinicalPriorityDescCheckedInAtAsc(d.getId(),
                List.of(QueueStatus.WAITING, QueueStatus.DOCTOR_READY, QueueStatus.CLAIMED, QueueStatus.IN_PROGRESS))
                .stream()
                .filter(a -> a.getStatus() == AppointmentStatus.BOOKED || a.getStatus() == AppointmentStatus.CONFIRMED)
                .toList();
    }

    private void audit(Appointment a, QueueStatus old, QueueStatus next, String event, UUID actor) {
        audits.save(QueueAuditEvent.builder().appointmentId(a.getId()).doctorId(a.getDoctorId()).actorUserId(actor)
                .eventType(event).previousStatus(old == null ? null : old.name()).newStatus(next.name()).build());
    }
}

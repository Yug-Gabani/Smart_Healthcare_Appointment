package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.OffsetDateTime;
import java.util.List;

/**
 * Background sweep that moves elapsed BOOKED/CONFIRMED appointments to
 * EXPIRED so analytics, patient dashboards, and slot utilization don't rely
 * on someone opening the row to notice the consult never happened. Runs
 * every 5 minutes (configurable via APPOINTMENT_EXPIRE_SWEEP_MS).
 *
 * The per-request fallback in AppointmentService.get()/hydrate() is kept so
 * a single page view still resolves the correct status even if the scheduler
 * is temporarily paused.
 */
@Service
public class AppointmentLifecycleScheduler {

    private static final Logger log = LoggerFactory.getLogger(AppointmentLifecycleScheduler.class);

    private final AppointmentRepository appointmentRepository;

    @Autowired(required = false)
    private BookingProperties bookingProperties;

    private final EarlyInvitationService earlyInvitationService;

    public AppointmentLifecycleScheduler(AppointmentRepository appointmentRepository, EarlyInvitationService earlyInvitationService) {
        this.appointmentRepository = appointmentRepository;
        this.earlyInvitationService = earlyInvitationService;
    }

    @Scheduled(fixedDelayString = "${app.booking.expire-sweep-ms:60000}", initialDelay = 30000)
    @Transactional
    public void sweepElapsedAppointments() {
        earlyInvitationService.expire();
        OffsetDateTime now = OffsetDateTime.now();
        List<Appointment> readyForCheckIn = appointmentRepository.findQueueStatusBefore(QueueStatus.SCHEDULED, now);
        for (Appointment appointment : readyForCheckIn) {
            appointment.setQueueStatus(QueueStatus.CHECK_IN_OPEN);
        }
        if (!readyForCheckIn.isEmpty()) appointmentRepository.saveAll(readyForCheckIn);
        int grace = bookingProperties != null ? bookingProperties.getExpireGraceMinutes() : 45;
        OffsetDateTime cutoff = OffsetDateTime.now().minusMinutes(grace);

        List<Appointment> stale = appointmentRepository.findLiveAppointmentsPastCutoff(cutoff);
        if (stale.isEmpty()) return;

        for (Appointment a : stale) {
            a.setStatus(AppointmentStatus.EXPIRED);
        }
        appointmentRepository.saveAll(stale);

        log.info("[APPT EXPIRE SWEEP] Marked {} elapsed appointments EXPIRED (cutoff {} min)",
                stale.size(), grace);
    }
}

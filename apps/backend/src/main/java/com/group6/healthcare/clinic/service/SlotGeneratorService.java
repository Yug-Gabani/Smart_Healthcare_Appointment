package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.util.HashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

/**
 * Materialises a doctor's weekly recurring schedule into concrete {@link DoctorSlot} rows.
 *
 * <p>Called whenever the doctor saves their weekly template or marks a leave. Slots are
 * automatically generated for the forward horizon. Future slots not referenced by any
 * appointment are deleted, and future slots referenced by existing/historical appointments
 * are soft-deactivated before regenerating from the active template so stale days never
 * linger on the patient schedule. Dates on which the doctor has marked leave or vacation
 * are suppressed from slot creation.
 */
@Service
public class SlotGeneratorService {

    public static final int DEFAULT_HORIZON_DAYS = 14;

    private final DoctorScheduleTemplateRepository templateRepository;
    private final DoctorSlotRepository slotRepository;
    private final DoctorLeaveRepository leaveRepository;

    @Value("${app.clinic.timezone:Asia/Kolkata}")
    private String clinicTimezone = "Asia/Kolkata";

    public SlotGeneratorService(DoctorScheduleTemplateRepository templateRepository,
                                DoctorSlotRepository slotRepository,
                                DoctorLeaveRepository leaveRepository) {
        this.templateRepository = templateRepository;
        this.slotRepository = slotRepository;
        this.leaveRepository = leaveRepository;
    }

    @Transactional
    public int regenerate(UUID doctorId) {
        return regenerate(doctorId, DEFAULT_HORIZON_DAYS);
    }

    @Transactional
    public int regenerate(UUID doctorId, int horizonDays) {
        ZoneId clinicZone = resolveClinicZone();
        ZonedDateTime nowZoned = ZonedDateTime.now(clinicZone);
        OffsetDateTime now = nowZoned.toOffsetDateTime();

        // Soft-deactivate any future slots referenced by appointments (avoids FK RESTRICT failures
        // on cancelled/live bookings while hiding removed days), then drop unreferenced future slots.
        slotRepository.deactivateReferencedFutureSlots(doctorId, now);
        slotRepository.deleteUnbookedFutureSlots(doctorId, now);

        List<DoctorScheduleTemplate> templates =
                templateRepository.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doctorId);
        if (templates.isEmpty()) return 0;

        LocalDate today = nowZoned.toLocalDate();
        return generateRange(doctorId, templates, clinicZone, now, today, horizonDays);
    }

    /**
     * Additive horizon top-up used by the background replenisher so rolling future days
     * are added without wiping manual slot closures or ad-hoc slots in the existing window.
     */
    @Transactional
    public int ensureHorizon(UUID doctorId, int horizonDays) {
        List<DoctorScheduleTemplate> templates =
                templateRepository.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doctorId);
        if (templates.isEmpty()) return 0;

        ZoneId clinicZone = resolveClinicZone();
        ZonedDateTime nowZoned = ZonedDateTime.now(clinicZone);
        OffsetDateTime now = nowZoned.toOffsetDateTime();
        LocalDate today = nowZoned.toLocalDate();

        Optional<OffsetDateTime> latestOpt = slotRepository.findLatestActiveSlotAt(doctorId);
        if (latestOpt.isEmpty() || !latestOpt.get().isAfter(now)) {
            return generateRange(doctorId, templates, clinicZone, now, today, horizonDays);
        }

        LocalDate latestDate = latestOpt.get().atZoneSameInstant(clinicZone).toLocalDate();
        LocalDate startDate = latestDate.plusDays(1);
        LocalDate horizonEnd = today.plusDays(horizonDays);
        if (!startDate.isBefore(horizonEnd)) {
            return 0;
        }
        int remainingDays = (int) java.time.temporal.ChronoUnit.DAYS.between(startDate, horizonEnd);
        return generateRange(doctorId, templates, clinicZone, now, startDate, remainingDays);
    }

    private int generateRange(UUID doctorId,
                              List<DoctorScheduleTemplate> templates,
                              ZoneId clinicZone,
                              OffsetDateTime now,
                              LocalDate startDate,
                              int numDays) {
        if (numDays <= 0) return 0;
        LocalDate horizonEnd = startDate.plusDays(numDays);

        List<DoctorLeave> leaves = leaveRepository.findOverlappingLeaves(doctorId, startDate, horizonEnd);
        Set<LocalDate> leaveDates = new HashSet<>();
        for (DoctorLeave l : leaves) {
            LocalDate cur = l.getStartDate();
            while (!cur.isAfter(l.getEndDate())) {
                leaveDates.add(cur);
                cur = cur.plusDays(1);
            }
        }

        int inserted = 0;

        for (int dayOffset = 0; dayOffset < numDays; dayOffset++) {
            LocalDate date = startDate.plusDays(dayOffset);
            if (leaveDates.contains(date)) {
                continue;
            }

            int isoDow = date.getDayOfWeek().getValue();  // 1..7 (1=Monday)
            for (DoctorScheduleTemplate t : templates) {
                if (t.getDayOfWeek() != isoDow) continue;
                LocalDateTime cursor = LocalDateTime.of(date, t.getStartTime());
                LocalDateTime cutoff = LocalDateTime.of(date, t.getEndTime());
                while (!cursor.plusMinutes(t.getSlotDurationMinutes()).isAfter(cutoff)) {
                    OffsetDateTime slotAt = cursor.atZone(clinicZone).toOffsetDateTime();
                    if (slotAt.isAfter(now)) {
                        Optional<DoctorSlot> existingOpt = slotRepository.findByDoctorIdAndSlotAt(doctorId, slotAt);
                        if (existingOpt.isPresent()) {
                            DoctorSlot existing = existingOpt.get();
                            if (!existing.isActive()) {
                                existing.setActive(true);
                                slotRepository.save(existing);
                                inserted++;
                            }
                        } else {
                            slotRepository.save(DoctorSlot.builder()
                                    .doctorId(doctorId)
                                    .slotAt(slotAt)
                                    .booked(false)
                                    .active(true)
                                    .build());
                            inserted++;
                        }
                    }
                    cursor = cursor.plusMinutes(t.getSlotDurationMinutes());
                }
            }
        }
        return inserted;
    }

    private ZoneId resolveClinicZone() {
        return ZoneId.of(clinicTimezone != null && !clinicTimezone.isBlank() ? clinicTimezone : "Asia/Kolkata");
    }
}

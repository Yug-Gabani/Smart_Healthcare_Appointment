package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.DoctorResponse;
import com.group6.healthcare.clinic.dto.SlotResponse;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import org.springframework.data.domain.PageRequest;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Collectors;

@Service
public class DoctorService {

    @org.springframework.beans.factory.annotation.Autowired(required = false)
    private RedisSlotReservationService redisSlotReservationService;

    @org.springframework.beans.factory.annotation.Autowired(required = false)
    private com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository templateRepository;

    @org.springframework.beans.factory.annotation.Autowired(required = false)
    private SlotGeneratorService slotGenerator;

    private final DoctorRepository doctorRepository;
    private final DoctorSlotRepository slotRepository;
    private final AppointmentWindowRepository windowRepository;

    public DoctorService(DoctorRepository doctorRepository, DoctorSlotRepository slotRepository, AppointmentWindowRepository windowRepository) {
        this.doctorRepository = doctorRepository;
        this.slotRepository = slotRepository;
        this.windowRepository = windowRepository;
    }

    @Transactional(readOnly = true)
    public List<DoctorResponse> listDoctors(String specialtyQuery, UUID hospitalId) {
        return listDoctors(specialtyQuery, hospitalId, null);
    }

    @Transactional(readOnly = true)
    public List<DoctorResponse> listDoctors(String specialtyQuery, UUID hospitalId, String query) {
        String spec = (specialtyQuery == null || specialtyQuery.isBlank()) ? null : specialtyQuery.trim();
        String q = (query == null || query.isBlank()) ? null : query.trim();
        List<Doctor> doctors;
        if (spec == null && hospitalId == null && q == null) {
            doctors = doctorRepository.findApprovedOrderByRatingDescFullNameAsc();
        } else if (q == null) {
            doctors = doctorRepository.searchByFilters(spec, hospitalId);
        } else {
            doctors = doctorRepository.searchByFiltersAndQuery(spec, hospitalId, q);
        }
        OffsetDateTime now = OffsetDateTime.now();
        return doctors.stream().map(d -> toResponse(d, now, 3)).toList();
    }

    @Transactional(readOnly = true)
    public List<DoctorResponse> publicSearch(String query, int limit) {
        String q = (query == null || query.isBlank()) ? null : query.trim();
        int bounded = Math.max(1, Math.min(limit, 20));
        OffsetDateTime now = OffsetDateTime.now();
        return doctorRepository.searchByFiltersAndQuery(null, null, q).stream()
                .limit(bounded)
                .map(d -> toResponse(d, now, 3))
                .toList();
    }

    /** Backwards-compatible single-arg overload. */
    @Transactional(readOnly = true)
    public List<DoctorResponse> listDoctors(String specialtyQuery) {
        return listDoctors(specialtyQuery, null);
    }

    @Transactional(readOnly = true)
    public DoctorResponse getDoctor(UUID doctorId) {
        Doctor d = doctorRepository.findById(doctorId)
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", doctorId));
        return toResponse(d, OffsetDateTime.now(), 8);
    }

    /**
     * Forward horizon returned by /slots — matches DoctorProfileService.SLOT_HORIZON_DAYS
     * plus a 1-day buffer so timezone offsets never clip the final day.
     */
    private static final int SLOT_LIST_HORIZON_DAYS = 31;

    @Transactional(readOnly = true)
    public List<SlotResponse> listOpenSlots(UUID doctorId) {
        doctorRepository.findById(doctorId)
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", doctorId));
        OffsetDateTime now = OffsetDateTime.now();
        OffsetDateTime horizonEnd = now.plusDays(SLOT_LIST_HORIZON_DAYS);
        List<DoctorSlot> slots = slotRepository.findActiveSlotsBetween(doctorId, now, horizonEnd);
        if (slots.isEmpty()) {
            return List.of();
        }

        // Batch-load all AppointmentWindow rows for this doctor's horizon in a single query
        // instead of issuing N+1 queries per slot.
        OffsetDateTime minStart = slots.get(0).getSlotAt().withMinute(0).withSecond(0).withNano(0);
        OffsetDateTime maxStart = slots.get(slots.size() - 1).getSlotAt().withMinute(0).withSecond(0).withNano(0);
        Map<Instant, AppointmentWindow> windowsByStart = windowRepository
                .findByDoctorIdAndWindowStartBetweenOrderByWindowStart(doctorId, minStart, maxStart)
                .stream()
                .collect(Collectors.toMap(
                        w -> w.getWindowStart().toInstant(),
                        w -> w,
                        (a, b) -> a));

        /*
         * Deliberately skip per-slot Redis getHoldMetadata here — doing one Redis
         * round-trip
         * per slot takes the endpoint from ~50ms to ~1.5s on a cold request. The hold
         * state
         * is re-checked (and atomically acquired) by slotsApi.hold the moment the
         * patient
         * clicks a slot to book, so showing a held slot as available in the list is at
         * worst
         * a brief visual lag: clicking it just fails the hold cleanly and the UI shows
         * the
         * error. Worth the trade for a snappy list.
         */
        return slots.stream()
                .map(s -> {
                    Instant hourStart = s.getSlotAt().withMinute(0).withSecond(0).withNano(0).toInstant();
                    AppointmentWindow w = windowsByStart.get(hourStart);
                    int capacity = w != null ? w.getCapacity() : 6;
                    int count = w != null ? w.getBookedCount() : 0;
                    boolean full = s.isBooked() || count >= capacity;
                    int remaining = s.isBooked() ? 0 : Math.max(0, capacity - count);
                    return new SlotResponse(s.getId(), s.getDoctorId(), s.getSlotAt(), full,
                            false, false, 0L, capacity, count, remaining);
                })
                .toList();
    }

    /**
     * Automatic rolling background task: runs every 6 hours to guarantee that
     * every approved doctor maintains a healthy 30-day forward booking window.
     */
    @Scheduled(cron = "0 0 */6 * * ?")
    @Transactional
    public void replenishAllApprovedDoctors() {
        List<Doctor> approved = doctorRepository.findApprovedOrderByRatingDescFullNameAsc();
        OffsetDateTime now = OffsetDateTime.now();
        for (Doctor doc : approved) {
            if (templateRepository == null || slotGenerator == null) continue;
            var templates = templateRepository.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doc.getId());
            if (templates.isEmpty()) continue;

            List<DoctorSlot> open = slotRepository.findOpenSlots(doc.getId(), now);
            if (open.size() < 24) {
                slotGenerator.ensureHorizon(doc.getId(), 30);
            }
        }
    }

    @Transactional
    public void replenishForwardSlots(Doctor doctor) {
        replenishForwardSlots(doctor, 30);
    }

    /**
     * Regenerate the forward slot window for a doctor from their own weekly
     * schedule template. A doctor without a template gets NO slots — new doctors
     * must set up their weekly availability through the profile UI before they
     * become bookable. This replaces the old hardcoded 09:30/10:30/11:30/
     * 14:00/15:30/17:00 weekday fallback, which had the system inventing
     * availability a doctor never signed off on.
     */
    @Transactional
    public void replenishForwardSlots(Doctor doctor, int daysAhead) {
        int horizon = Math.max(7, daysAhead);

        if (templateRepository == null || slotGenerator == null)
            return;

        var templates = templateRepository.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doctor.getId());
        if (templates.isEmpty())
            return;

        slotGenerator.regenerate(doctor.getId(), horizon);
    }

    private DoctorResponse toResponse(Doctor d, OffsetDateTime from, int limit) {
        List<DoctorSlot> openSlots = slotRepository.findOpenSlotsLimited(
                d.getId(), from, PageRequest.of(0, Math.max(1, limit)));
        List<DoctorResponse.SlotSummary> previews = openSlots.stream()
                .map(s -> new DoctorResponse.SlotSummary(s.getId(), s.getSlotAt()))
                .toList();
        int totalOpen = (int) slotRepository.countActiveOpenSlots(
                d.getId(), from, from.plusDays(SLOT_LIST_HORIZON_DAYS));
        return new DoctorResponse(
                d.getId(),
                d.getFullName(),
                d.getSpecialty(),
                d.getHospital(),
                d.getHospitalId(),
                d.getAvatarUrl(),
                d.getRating(),
                d.getReviewCount() != null ? d.getReviewCount() : 0,
                d.getBio(),
                d.getYearsExperience(),
                d.getConsultationFee(),
                d.getLanguages(),
                previews,
                totalOpen);
    }
}

package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest;
import com.group6.healthcare.clinic.dto.DoctorLeaveResponse;
import com.group6.healthcare.clinic.dto.DoctorMeResponse;
import com.group6.healthcare.clinic.dto.ReplaceScheduleRequest;
import com.group6.healthcare.clinic.dto.ScheduleTemplateDto;
import com.group6.healthcare.clinic.dto.UpdateDoctorProfileRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

@Service
public class DoctorProfileService {

    /**
     * Forward slot-generation window. Matches DoctorService.replenishForwardSlots,
     * so saving a schedule and the 6-hour replenish cron produce the same horizon
     * instead of the 14/30 split that left patients seeing slots vanish after day 14.
     */
    public static final int SLOT_HORIZON_DAYS = 30;
    private static final Set<Integer> ALLOWED_SLOT_DURATIONS = Set.of(15, 20, 30, 45, 60);

    @Value("${app.clinic.timezone:Asia/Kolkata}")
    private String clinicTimezone = "Asia/Kolkata";

    private static final Logger log = LoggerFactory.getLogger(DoctorProfileService.class);

    private final DoctorRepository doctorRepository;
    private final DoctorScheduleTemplateRepository templateRepository;
    private final DoctorSlotRepository slotRepository;
    private final DoctorLeaveRepository leaveRepository;
    private final SlotGeneratorService slotGenerator;

    @PersistenceContext
    private EntityManager em;

    @Autowired(required = false)
    private AppointmentRepository appointmentRepository;

    @Autowired(required = false)
    private RedisSlotReservationService redisSlotReservationService;

    @Autowired(required = false)
    private UserRepository userRepository;

    @Autowired(required = false)
    private UserNotificationService notificationService;

    public DoctorProfileService(DoctorRepository doctorRepository,
                                DoctorScheduleTemplateRepository templateRepository,
                                DoctorSlotRepository slotRepository,
                                DoctorLeaveRepository leaveRepository,
                                SlotGeneratorService slotGenerator) {
        this.doctorRepository = doctorRepository;
        this.templateRepository = templateRepository;
        this.slotRepository = slotRepository;
        this.leaveRepository = leaveRepository;
        this.slotGenerator = slotGenerator;
    }

    @Transactional(readOnly = true)
    public DoctorMeResponse getMyProfile(UUID userId) {
        Doctor d = findByUserId(userId);
        List<ScheduleTemplateDto> templates = templateRepository
                .findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(d.getId())
                .stream()
                .map(t -> new ScheduleTemplateDto(
                        t.getId(), t.getDayOfWeek(), t.getStartTime(), t.getEndTime(),
                        t.getSlotDurationMinutes()))
                .toList();
        return toResponse(d, templates);
    }

    @Transactional
    public DoctorMeResponse updateMyProfile(UUID userId, UpdateDoctorProfileRequest req) {
        Doctor d = findByUserId(userId);
        if (d.getStatus() == DoctorStatus.PENDING) {
            throw new BusinessRuleException("Profile is locked while pending admin review");
        }
        if (req.fullName() != null)           d.setFullName(req.fullName());
        if (req.specialty() != null)          d.setSpecialty(req.specialty());
        if (req.hospitalName() != null)       d.setHospital(req.hospitalName());
        if (req.hospitalId() != null)         d.setHospitalId(req.hospitalId());
        if (req.bio() != null)                d.setBio(req.bio());
        if (req.avatarUrl() != null)          d.setAvatarUrl(req.avatarUrl());
        if (req.registrationNumber() != null) d.setRegistrationNumber(req.registrationNumber());
        if (req.yearsExperience() != null)    d.setYearsExperience(req.yearsExperience());
        if (req.consultationFee() != null)    d.setConsultationFee(req.consultationFee());
        if (req.languages() != null)          d.setLanguages(req.languages());
        doctorRepository.save(d);
        return getMyProfile(userId);
    }

    @Transactional
    public DoctorMeResponse resubmitForReview(UUID userId) {
        Doctor d = findByUserId(userId);
        if (d.getStatus() != DoctorStatus.REJECTED && d.getStatus() != DoctorStatus.SUSPENDED) {
            throw new BusinessRuleException("Only rejected or suspended profiles can be re-submitted");
        }
        boolean wasSuspended = d.getStatus() == DoctorStatus.SUSPENDED;
        d.setStatus(DoctorStatus.PENDING);
        d.setRejectionReason(null);
        d.setSubmittedAt(OffsetDateTime.now());
        d.setReviewedAt(null);
        d.setReviewedBy(null);
        doctorRepository.save(d);

        notifyAdminsOfResubmission(d, wasSuspended);
        return getMyProfile(userId);
    }

    private void notifyAdminsOfResubmission(Doctor d, boolean wasSuspended) {
        if (notificationService == null || userRepository == null) {
            return;
        }
        try {
            String title = wasSuspended ? "Suspended doctor re-applied" : "Doctor profile resubmitted";
            String specialty = d.getSpecialty() != null ? d.getSpecialty() : "General";
            String message = String.format("Dr. %s (%s) has re-applied for verification review.",
                    d.getFullName(), specialty);
            List<User> admins = userRepository.findByRole(Role.ADMIN);
            for (User admin : admins) {
                notificationService.notify(
                        admin.getId(),
                        NotificationType.SYSTEM,
                        title,
                        message,
                        "/admin#doctors",
                        d.getId().toString()
                );
            }
        } catch (Exception ex) {
            log.warn("Failed to notify admins of doctor {} resubmission: {}", d.getId(), ex.getMessage());
        }
    }

    @Transactional
    public DoctorMeResponse replaceSchedule(UUID userId, ReplaceScheduleRequest req) {
        Doctor d = findByUserId(userId);
        if (d.getStatus() == DoctorStatus.PENDING) {
            throw new BusinessRuleException("Schedule is locked while pending admin review");
        }
        for (ScheduleTemplateDto dto : req.templates()) {
            if (!dto.endTime().isAfter(dto.startTime())) {
                throw new BusinessRuleException("End time must be after start time");
            }
            if (!ALLOWED_SLOT_DURATIONS.contains(dto.slotDurationMinutes())) {
                throw new BusinessRuleException("Slot duration must be 15, 20, 30, 45, or 60 minutes");
            }
        }
        templateRepository.deleteByDoctorId(d.getId());
        for (ScheduleTemplateDto dto : req.templates()) {
            templateRepository.save(DoctorScheduleTemplate.builder()
                    .doctorId(d.getId())
                    .dayOfWeek(dto.dayOfWeek())
                    .startTime(dto.startTime())
                    .endTime(dto.endTime())
                    .slotDurationMinutes(dto.slotDurationMinutes())
                    .build());
        }
        slotGenerator.regenerate(d.getId(), SLOT_HORIZON_DAYS);
        return getMyProfile(userId);
    }

    @Transactional
    public DoctorSlot addAdHocSlot(UUID userId, OffsetDateTime slotAt) {
        Doctor d = findByUserId(userId);
        if (d.getStatus() == DoctorStatus.PENDING) {
            throw new BusinessRuleException("Slots are locked while pending admin review");
        }
        if (slotAt.isBefore(OffsetDateTime.now())) {
            throw new BusinessRuleException("Slot time must be in the future");
        }
        ZoneId clinicZone = resolveClinicZone();
        // Reject an ad-hoc slot that lands on one of the doctor's own leave
        // dates — otherwise patients see an available slot on a day the
        // doctor is on vacation.
        if (leaveRepository.isDoctorOnLeave(d.getId(), slotAt.atZoneSameInstant(clinicZone).toLocalDate())) {
            throw new BusinessRuleException(
                    "Cannot add a slot on a leave date — cancel the leave first or pick another day");
        }
        // Reject active duplicates up front — without this the DB UNIQUE (doctor_id,
        // slot_at) throws a DataIntegrityViolationException that surfaces as a
        // generic 500. A friendly 409 keeps the UI usable.
        Optional<DoctorSlot> existingOpt = slotRepository.findByDoctorIdAndSlotAt(d.getId(), slotAt);
        if (existingOpt.isPresent()) {
            DoctorSlot existing = existingOpt.get();
            if (existing.isActive()) {
                throw new ConflictException("A slot already exists at this time");
            }
            existing.setActive(true);
            existing.setBooked(false);
            return slotRepository.save(existing);
        }
        return slotRepository.save(DoctorSlot.builder()
                .doctorId(d.getId())
                .slotAt(slotAt)
                .booked(false)
                .active(true)
                .build());
    }

    @Transactional
    public void deleteSlot(UUID userId, UUID slotId) {
        Doctor d = findByUserId(userId);
        DoctorSlot s = slotRepository.findById(slotId)
                .orElseThrow(() -> new ResourceNotFoundException("Slot", slotId));
        if (!s.getDoctorId().equals(d.getId())) {
            throw new BusinessRuleException("Cannot delete another doctor's slot");
        }
        if (s.isBooked() || (appointmentRepository != null && appointmentRepository.existsLiveBySlotId(slotId))) {
            throw new BusinessRuleException("Cannot delete a booked slot");
        }
        if (appointmentRepository != null && appointmentRepository.existsBySlotId(slotId)) {
            s.setActive(false);
            slotRepository.save(s);
        } else {
            slotRepository.delete(s);
        }
        // If a patient was mid-checkout on this slot, their Redis hold would
        // outlive the row and send them to a 404 after Razorpay returns.
        // Drop the hold so the UI can show "slot removed by doctor" cleanly.
        if (redisSlotReservationService != null) {
            redisSlotReservationService.purgeAnyHold(slotId);
        }
    }

    // ---------- Doctor Vacations / Leaves ----------

    @Transactional
    public DoctorLeaveResponse createLeave(UUID userId, CreateDoctorLeaveRequest req) {
        Doctor d = findByUserId(userId);
        if (d.getStatus() == DoctorStatus.PENDING) {
            throw new BusinessRuleException("Leaves cannot be marked while pending admin review");
        }
        ZoneId clinicZone = resolveClinicZone();
        LocalDate today = LocalDate.now(clinicZone);
        if (req.startDate().isAfter(req.endDate())) {
            throw new BusinessRuleException("Start date cannot be after end date");
        }
        if (req.endDate().isBefore(today)) {
            throw new BusinessRuleException("Leave end date cannot be in the past");
        }
        if (req.startDate().isBefore(today)) {
            throw new BusinessRuleException("Leave start date cannot be in the past");
        }

        // Guard: don't let the doctor silently cover existing live appointments
        // with a leave. If any BOOKED/CONFIRMED appointment falls inside the
        // range, the doctor has to cancel or reschedule those first — surfacing
        // the conflict instead of stranding patients.
        if (appointmentRepository != null) {
            OffsetDateTime from = req.startDate().atStartOfDay(clinicZone).toOffsetDateTime();
            OffsetDateTime to = req.endDate().atTime(23, 59, 59, 999_999_999).atZone(clinicZone).toOffsetDateTime();
            List<Appointment> clashes = appointmentRepository.findLiveByDoctorAndSlotBetween(d.getId(), from, to);
            if (!clashes.isEmpty()) {
                throw new ConflictException(String.format(
                        "Cannot mark leave: %d appointment(s) are already booked in that window. " +
                        "Cancel or reschedule them before marking leave.",
                        clashes.size()));
            }
        }

        // Guard: overlapping leaves are meaningless and clutter the list.
        List<DoctorLeave> overlapping = leaveRepository.findOverlappingLeaves(
                d.getId(), req.startDate(), req.endDate());
        if (!overlapping.isEmpty()) {
            throw new ConflictException("This leave overlaps an existing leave period");
        }

        DoctorLeave leave = DoctorLeave.builder()
                .doctorId(d.getId())
                .startDate(req.startDate())
                .endDate(req.endDate())
                .reason(req.reason() != null && !req.reason().isBlank() ? req.reason().trim() : "Scheduled leave")
                .build();
        leave = leaveRepository.save(leave);

        // Regenerate the forward horizon. SlotGeneratorService already drops
        // unbooked future slots on leave dates and skips generation for them,
        // so we don't need a separate deleteUnbookedSlotsBetween call here.
        slotGenerator.regenerate(d.getId(), SLOT_HORIZON_DAYS);

        return toLeaveResponse(leave);
    }

    @Transactional(readOnly = true)
    public List<DoctorLeaveResponse> listLeaves(UUID userId) {
        Doctor d = findByUserId(userId);
        return leaveRepository.findByDoctorIdOrderByStartDateAsc(d.getId())
                .stream()
                .map(this::toLeaveResponse)
                .toList();
    }

    @Transactional
    public void deleteLeave(UUID userId, UUID leaveId) {
        Doctor d = findByUserId(userId);
        DoctorLeave leave = leaveRepository.findById(leaveId)
                .orElseThrow(() -> new ResourceNotFoundException("Doctor leave", leaveId));
        if (!leave.getDoctorId().equals(d.getId())) {
            throw new BusinessRuleException("Cannot delete another doctor's leave");
        }
        leaveRepository.delete(leave);

        // Regenerate the forward horizon, restoring unbooked slots for previously suppressed dates
        slotGenerator.regenerate(d.getId(), SLOT_HORIZON_DAYS);
    }

    // ---------- helpers ----------

    private ZoneId resolveClinicZone() {
        return ZoneId.of(clinicTimezone != null && !clinicTimezone.isBlank() ? clinicTimezone : "Asia/Kolkata");
    }

    private Doctor findByUserId(UUID userId) {
        return doctorRepository.findByUserId(userId)
                .orElseThrow(() -> new ResourceNotFoundException("Doctor profile for user", userId));
    }

    private DoctorLeaveResponse toLeaveResponse(DoctorLeave l) {
        return new DoctorLeaveResponse(
                l.getId(),
                l.getDoctorId(),
                l.getStartDate(),
                l.getEndDate(),
                l.getReason(),
                l.getCreatedAt()
        );
    }

    private DoctorMeResponse toResponse(Doctor d, List<ScheduleTemplateDto> templates) {
        return new DoctorMeResponse(
                d.getId(), d.getUserId(), d.getFullName(), d.getSpecialty(), d.getHospital(),
                d.getHospitalId(), d.getAvatarUrl(), d.getRating(),
                d.getReviewCount() != null ? d.getReviewCount() : 0,
                d.getBio(), d.getStatus(),
                d.getRegistrationNumber(), d.getYearsExperience(), d.getConsultationFee(),
                d.getLanguages(), d.getRejectionReason(), d.getSubmittedAt(), d.getReviewedAt(),
                templates);
    }
}

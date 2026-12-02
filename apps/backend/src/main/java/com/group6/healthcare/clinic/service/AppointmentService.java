package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.AppointmentResponse;
import com.group6.healthcare.clinic.dto.AttachmentResponse;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.EarlyConsultationInvitationRepository;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.entity.ClinicalPriority;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.time.OffsetDateTime;

@Service
public class AppointmentService {

    private final AppointmentRepository appointmentRepository;
    private final DoctorRepository doctorRepository;
    private final DoctorSlotRepository slotRepository;
    private final TriageAssessmentRepository triageRepository;
    private final UserRepository userRepository;
    private final FileStorageService fileStorageService;

    @Autowired(required = false)
    private RefundService refundService;

    @Autowired(required = false)
    private RedisSlotReservationService redisSlotReservationService;

    @Autowired(required = false)
    private UserNotificationService notificationService;

    @Autowired(required = false)
    private PaymentOrderRepository paymentOrderRepository;

    @Autowired(required = false)
    private BookingProperties bookingProperties;

    @Autowired(required = false)
    private ConsultationSessionRepository consultationSessionRepository;

    @Autowired(required = false)
    private AppointmentWindowRepository appointmentWindowRepository;

    @Autowired(required = false)
    private EarlyConsultationInvitationRepository earlyConsultationInvitationRepository;

    public AppointmentService(AppointmentRepository appointmentRepository,
                              DoctorRepository doctorRepository,
                              DoctorSlotRepository slotRepository,
                              TriageAssessmentRepository triageRepository,
                              UserRepository userRepository,
                              FileStorageService fileStorageService) {
        this.appointmentRepository = appointmentRepository;
        this.doctorRepository = doctorRepository;
        this.slotRepository = slotRepository;
        this.triageRepository = triageRepository;
        this.userRepository = userRepository;
        this.fileStorageService = fileStorageService;
    }

    @Transactional
    public AppointmentResponse book(UUID patientId, BookAppointmentRequest req) {
        Doctor doctor = doctorRepository.findById(req.doctorId())
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", req.doctorId()));

        // Payment gate — verify the booking is backed by a PAID order for this
        // same patient, not yet linked to another appointment. Off under the
        // test profile so legacy fixtures that build bookings in-process
        // without routing through Razorpay still work.
        PaymentOrder paidOrder = verifyPaymentOrderOrThrow(patientId, req.paymentOrderId());

        // Pessimistic lock prevents two patients racing on the same slot row.
        DoctorSlot slot = slotRepository.findForUpdate(req.slotId())
                .orElseThrow(() -> new ResourceNotFoundException("Slot", req.slotId()));

        if (!slot.getDoctorId().equals(doctor.getId())) {
            throw new BusinessRuleException("Slot does not belong to the selected doctor");
        }
        if (!slot.isActive() || slot.isBooked()) {
            throw new ConflictException("Slot is no longer available");
        }
        // Redis 2-Phase Concurrency Guard: Check if slot has an active soft hold by another patient
        if (redisSlotReservationService != null && !redisSlotReservationService.isSlotAvailableForPatient(req.slotId(), patientId)) {
            RedisSlotReservationService.HoldMetadata holdMeta = redisSlotReservationService.getHoldMetadata(req.slotId(), patientId);
            throw new ConflictException(String.format(
                    "Slot is currently reserved by another patient (expires in %ds). Please choose another slot.",
                    holdMeta.remainingSeconds()));
        }

        TriageAssessment assessment = null;
        if (req.assessmentId() != null) {
            assessment = triageRepository.findById(req.assessmentId())
                    .orElseThrow(() -> new ResourceNotFoundException("TriageAssessment", req.assessmentId()));
            if (!assessment.getPatientId().equals(patientId)) {
                throw new BusinessRuleException("Triage assessment belongs to a different patient");
            }
        }

        AppointmentWindow window = null;
        if (appointmentWindowRepository != null) {
            OffsetDateTime start = slot.getSlotAt().withMinute(0).withSecond(0).withNano(0);
            OffsetDateTime end = start.plusHours(1);
            window = appointmentWindowRepository.findByDoctorIdAndWindowStartAndWindowEnd(doctor.getId(), start, end)
                    .orElseGet(() -> appointmentWindowRepository.save(AppointmentWindow.builder()
                            .doctorId(doctor.getId()).windowDate(start.toLocalDate()).windowStart(start).windowEnd(end)
                            .capacity(bookingProperties != null ? bookingProperties.getDefaultWindowCapacity() : 6)
                            .bookedCount(0).status(AppointmentWindowStatus.OPEN).timezone(start.getOffset().getId()).build()));
            window = appointmentWindowRepository.findForUpdate(window.getId()).orElse(window);
            if (window.getBookedCount() >= window.getCapacity()) throw new ConflictException("Appointment window is full");
            window.setBookedCount(window.getBookedCount() + 1);
            if (window.getBookedCount() >= window.getCapacity()) window.setStatus(AppointmentWindowStatus.FULL);
            appointmentWindowRepository.save(window);
        }

        Urgency urgency = assessment != null ? assessment.getUrgency() : Urgency.ROUTINE;
        String complaint = assessment != null ? assessment.getChiefComplaint() : null;

        Appointment appt = Appointment.builder()
                .patientId(patientId)
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .assessmentId(assessment != null ? assessment.getId() : null)
                .consultationType(req.consultationType())
                .urgency(urgency)
                .status(AppointmentStatus.BOOKED)
                .chiefComplaint(complaint)
                .paymentOrderId(paidOrder != null ? paidOrder.getId() : null)
                .appointmentWindowId(window != null ? window.getId() : null)
                .originalWindowStart(window != null ? window.getWindowStart() : slot.getSlotAt())
                .originalWindowEnd(window != null ? window.getWindowEnd() : slot.getSlotAt().plusHours(1))
                .checkInOpenAt((window != null ? window.getWindowStart() : slot.getSlotAt()).minusMinutes(bookingProperties != null ? bookingProperties.getCheckInOpenMinutesBeforeWindow() : 15))
                .queueStatus(QueueStatus.SCHEDULED)
                .clinicalPriority(ClinicalPriority.ROUTINE)
                .build();
        appt = appointmentRepository.save(appt);

        // Write the appointment id back on the payment order so refund lookups,
        // receipt generation, and the Kafka receipt event all resolve from
        // either side. Same transaction → either both land or neither does.
        if (paidOrder != null) {
            paidOrder.setAppointmentId(appt.getId());
            paymentOrderRepository.save(paidOrder);
        }

        // Phase 2: Hard Commit completed — release Redis soft reservation
        if (redisSlotReservationService != null) {
            redisSlotReservationService.releaseHold(slot.getId(), patientId);
        }

        if (req.attachmentIds() != null && !req.attachmentIds().isEmpty()) {
            fileStorageService.linkAttachmentsToAppointment(req.attachmentIds(), appt.getId());
        }

        User patient = userRepository.findById(patientId).orElse(null);
        if (notificationService != null && doctor.getUserId() != null) {
            String patName = patient != null ? patient.getFullName() : "A patient";
            notificationService.notifyOnce(
                    doctor.getUserId(),
                    NotificationType.APPOINTMENT_UPDATE,
                    "New appointment booked",
                    patName + " scheduled a " + req.consultationType().name().toLowerCase() + " consultation.",
                    "/doctor#my-queue",
                    appt.getId().toString() + ":BOOKED"
            );
        }
        return toResponse(appt, doctor, slot, patient);
    }

    /**
     * Validates the payment gate and returns the paid order (or null when the
     * gate is disabled and no order id was supplied). Throws a user-facing
     * exception whenever the gate is on but the order is missing, not paid,
     * owned by someone else, or already attached to another appointment.
     */
    private PaymentOrder verifyPaymentOrderOrThrow(UUID patientId, UUID paymentOrderId) {
        boolean required = bookingProperties != null && bookingProperties.isRequirePaidOrder();

        if (!required) {
            if (paymentOrderId == null || paymentOrderRepository == null) return null;
            // Gate off, but an id was provided — honour the link if we can resolve it.
            return paymentOrderRepository.findById(paymentOrderId).orElse(null);
        }

        if (paymentOrderId == null) {
            throw new BusinessRuleException("paymentOrderId is required — complete payment before booking");
        }
        if (paymentOrderRepository == null) {
            // Defensive: payment module should always be present when gate is on.
            throw new BusinessRuleException("Payment module unavailable; cannot verify booking");
        }

        PaymentOrder po = paymentOrderRepository.findById(paymentOrderId)
                .orElseThrow(() -> new ResourceNotFoundException("PaymentOrder", paymentOrderId));

        if (po.getStatus() != PaymentOrder.Status.PAID) {
            throw new BusinessRuleException("Payment is not completed (status: " + po.getStatus() + ")");
        }
        if (po.getPatientId() != null && !po.getPatientId().equals(patientId)) {
            throw new BusinessRuleException("Payment order belongs to a different patient");
        }
        if (po.getAppointmentId() != null) {
            throw new ConflictException("Payment order is already linked to another appointment");
        }
        return po;
    }

    @Transactional
    public List<AppointmentResponse> listForPatient(UUID patientId) {
        List<Appointment> appointments = appointmentRepository.findByPatientIdOrderByCreatedAtDesc(patientId);
        return hydrate(appointments, patientId, null);
    }

    public enum DoctorQueueScope { ACTIVE, PAST, ALL }

    @Transactional
    public List<AppointmentResponse> listForDoctor(UUID doctorUserId, DoctorQueueScope scope) {
        return doctorRepository.findByUserId(doctorUserId)
                .map(doctor -> {
                    List<AppointmentStatus> statuses = switch (scope) {
                        case ACTIVE -> List.of(AppointmentStatus.BOOKED, AppointmentStatus.CONFIRMED);
                        case PAST   -> List.of(AppointmentStatus.COMPLETED, AppointmentStatus.NO_SHOW,
                                               AppointmentStatus.CANCELLED, AppointmentStatus.EXPIRED);
                        case ALL    -> List.of(AppointmentStatus.BOOKED, AppointmentStatus.CONFIRMED,
                                               AppointmentStatus.COMPLETED, AppointmentStatus.NO_SHOW,
                                               AppointmentStatus.CANCELLED, AppointmentStatus.EXPIRED);
                    };
                    List<Appointment> appointments = appointmentRepository
                            .findByDoctorIdAndStatusInOrderByCreatedAtDesc(doctor.getId(), statuses);
                    return hydrate(appointments, null, doctor.getId());
                })
                .orElseGet(List::of);
    }

    /** Backwards-compatible overload — defaults to the active queue. */
    @Transactional(readOnly = true)
    public List<AppointmentResponse> listForDoctor(UUID doctorUserId) {
        return listForDoctor(doctorUserId, DoctorQueueScope.ACTIVE);
    }

    /**
     * Doctor-side action on their own appointment. Fails fast on illegal transitions and
     * on cross-doctor access. OVERRIDE_URGENCY records the clinician's reason in `notes`
     * (prepended) so DR-16 traceability is preserved without a separate audit column.
     */
    @Transactional
    public AppointmentResponse doctorAction(UUID doctorUserId,
                                            UUID appointmentId,
                                            PatchAppointmentRequest req) {
        Doctor doctor = doctorRepository.findByUserId(doctorUserId)
                .orElseThrow(() -> new BusinessRuleException("Signed-in user is not linked to a doctor profile"));

        Appointment appt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));
        if (!appt.getDoctorId().equals(doctor.getId())) {
            throw new BusinessRuleException("Appointment belongs to a different doctor");
        }
        if (appt.getStatus() == AppointmentStatus.CANCELLED) {
            throw new BusinessRuleException("Cannot act on a cancelled appointment");
        }

        switch (req.action()) {
            case ACCEPT -> {
                if (appt.getStatus() != AppointmentStatus.BOOKED) {
                    throw new BusinessRuleException("Only BOOKED appointments can be accepted (was "
                            + appt.getStatus() + ")");
                }
                appt.setStatus(AppointmentStatus.CONFIRMED);
            }
            case START -> {
                if (appt.getStatus() == AppointmentStatus.COMPLETED
                        || appt.getStatus() == AppointmentStatus.NO_SHOW
                        || appt.getStatus() == AppointmentStatus.EXPIRED) {
                    throw new BusinessRuleException("Appointment is already " + appt.getStatus());
                }
                appt.setStatus(AppointmentStatus.CONFIRMED);
            }
            case COMPLETE -> {
                if (appt.getStatus() == AppointmentStatus.COMPLETED
                        || appt.getStatus() == AppointmentStatus.NO_SHOW
                        || appt.getStatus() == AppointmentStatus.EXPIRED) {
                    throw new BusinessRuleException("Appointment is already " + appt.getStatus());
                }
                appt.setStatus(AppointmentStatus.COMPLETED);
                appt.setQueueStatus(QueueStatus.COMPLETED);
                appt.setEligibleForWaitingRoom(false);
                if (appt.getConsultationType() == ConsultationType.VIDEO && consultationSessionRepository != null) {
                    consultationSessionRepository.findByAppointmentId(appt.getId()).ifPresent(session -> {
                        if (session.getStatus() != ConsultationSessionStatus.COMPLETED) {
                            session.setStatus(ConsultationSessionStatus.COMPLETED);
                            if (session.getEndedAt() == null) {
                                session.setEndedAt(java.time.OffsetDateTime.now());
                            }
                            if (session.getSummaryChiefComplaint() == null || session.getSummaryChiefComplaint().isBlank()) {
                                session.setSummaryChiefComplaint(appt.getChiefComplaint());
                            }
                            if ((session.getSummaryDoctorAdvice() == null || session.getSummaryDoctorAdvice().isBlank())
                                    && req.notes() != null && !req.notes().isBlank()) {
                                session.setSummaryDoctorAdvice(req.notes().trim());
                            }
                            consultationSessionRepository.save(session);
                        }
                    });
                }
            }
            case NO_SHOW -> {
                if (appt.getStatus() == AppointmentStatus.COMPLETED
                        || appt.getStatus() == AppointmentStatus.NO_SHOW
                        || appt.getStatus() == AppointmentStatus.EXPIRED) {
                    throw new BusinessRuleException("Appointment is already " + appt.getStatus());
                }
                appt.setStatus(AppointmentStatus.NO_SHOW);
                appt.setQueueStatus(QueueStatus.NO_SHOW);
                appt.setEligibleForWaitingRoom(false);
            }
            case OVERRIDE_URGENCY -> {
                if (req.urgency() == null) {
                    throw new BusinessRuleException("OVERRIDE_URGENCY requires `urgency`");
                }
                if (req.reason() == null || req.reason().isBlank()) {
                    throw new BusinessRuleException("OVERRIDE_URGENCY requires a `reason`");
                }
                Urgency previous = appt.getUrgency();
                appt.setUrgency(req.urgency());
                String displayName = doctor.getFullName();
                if (displayName != null && displayName.toLowerCase().startsWith("dr. ")) {
                    displayName = displayName.substring(4);
                }
                String stamp = String.format("[OVERRIDE %s→%s by Dr. %s] %s",
                        previous, req.urgency(), displayName, req.reason());
                appt.setNotes(appt.getNotes() == null ? stamp : stamp + "\n" + appt.getNotes());
            }
        }

        if (req.notes() != null && !req.notes().isBlank() && req.action() != PatchAppointmentRequest.Action.OVERRIDE_URGENCY) {
            String addition = "[" + req.action() + "] " + req.notes();
            appt.setNotes(appt.getNotes() == null ? addition : appt.getNotes() + "\n" + addition);
        }

        appointmentRepository.save(appt);

        DoctorSlot slot = slotRepository.findById(appt.getSlotId()).orElse(null);
        User patient = userRepository.findById(appt.getPatientId()).orElse(null);

        if (notificationService != null) {
            String docName = doctor.getFullName() != null && doctor.getFullName().toLowerCase().startsWith("dr. ")
                    ? doctor.getFullName()
                    : "Dr. " + (doctor.getFullName() != null ? doctor.getFullName() : "Doctor");
            if (req.action() == PatchAppointmentRequest.Action.ACCEPT) {
                notificationService.notifyOnce(
                        appt.getPatientId(),
                        NotificationType.APPOINTMENT_UPDATE,
                        "Appointment confirmed",
                        docName + " confirmed your consultation.",
                        "/appointments",
                        appt.getId().toString() + ":CONFIRMED"
                );
            } else if (req.action() == PatchAppointmentRequest.Action.START) {
                notificationService.notifyOnce(
                        appt.getPatientId(),
                        NotificationType.CALL_INVITATION,
                        docName + " started your video call",
                        "Your consultation room is active now. Click to join.",
                        "/consultation/" + appt.getId(),
                        appt.getId().toString()
                );
            }
        }

        return toResponse(appt, doctor, slot, patient);
    }

    @Transactional
    public AppointmentResponse cancel(UUID patientId, UUID appointmentId) {
        Appointment appt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));
        if (!appt.getPatientId().equals(patientId)) {
            throw new BusinessRuleException("Appointment belongs to a different patient");
        }
        if (appt.getStatus() == AppointmentStatus.CANCELLED
                || appt.getStatus() == AppointmentStatus.COMPLETED
                || appt.getStatus() == AppointmentStatus.NO_SHOW
                || appt.getStatus() == AppointmentStatus.EXPIRED) {
            throw new BusinessRuleException("Appointment cannot be cancelled from status " + appt.getStatus());
        }

        if (refundService != null) {
            refundService.processCancelAndRefund(appointmentId, patientId, null);
            Appointment updated = appointmentRepository.findById(appointmentId).orElse(appt);
            releaseWindowSeat(updated);
            Doctor doctor = doctorRepository.findById(updated.getDoctorId()).orElse(null);
            DoctorSlot slot = slotRepository.findById(updated.getSlotId()).orElse(null);
            User patient = userRepository.findById(patientId).orElse(null);
            return toResponse(updated, doctor, slot, patient);
        }

        appt.setStatus(AppointmentStatus.CANCELLED);
        appt.setQueueStatus(QueueStatus.CANCELLED);
        appt.setEligibleForWaitingRoom(false);
        appointmentRepository.save(appt);
        releaseWindowSeat(appt);

        // free the slot
        slotRepository.findById(appt.getSlotId()).ifPresent(s -> {
            s.setBooked(false);
            slotRepository.save(s);
        });

        Doctor doctor = doctorRepository.findById(appt.getDoctorId()).orElse(null);
        DoctorSlot slot = slotRepository.findById(appt.getSlotId()).orElse(null);
        User patient = userRepository.findById(patientId).orElse(null);
        return toResponse(appt, doctor, slot, patient);
    }

    private void releaseWindowSeat(Appointment appt) {
        if (appointmentWindowRepository == null || appt == null || appt.getAppointmentWindowId() == null) {
            return;
        }
        appointmentWindowRepository.findForUpdate(appt.getAppointmentWindowId()).ifPresent(window -> {
            if (window.getBookedCount() > 0) {
                window.setBookedCount(window.getBookedCount() - 1);
            }
            if (window.getStatus() == AppointmentWindowStatus.FULL
                    && window.getBookedCount() < window.getCapacity()) {
                window.setStatus(AppointmentWindowStatus.OPEN);
            }
            appointmentWindowRepository.save(window);
        });
    }

    /**
     * Patient-initiated reschedule: same appointment, new slot on the same doctor.
     * Pessimistically locks BOTH slot rows (old and new) and swaps atomically.
     * Fails fast if the new slot belongs to a different doctor, is already booked,
     * is in the past, or is held by another patient (Redis soft hold).
     *
     * <p>The appointment is reset to {@link AppointmentStatus#BOOKED} because
     * doctor-side confirmation attached to the old time doesn't carry over to the
     * new time. Cancellation/refund state is left untouched — an already cancelled
     * appointment cannot be rescheduled.</p>
     */
    @Transactional
    public AppointmentResponse reschedule(UUID patientId, UUID appointmentId, UUID newSlotId) {
        Appointment appt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));
        if (!appt.getPatientId().equals(patientId)) {
            throw new BusinessRuleException("Appointment belongs to a different patient");
        }
        if (appt.getStatus() != AppointmentStatus.BOOKED
                && appt.getStatus() != AppointmentStatus.CONFIRMED) {
            throw new BusinessRuleException(
                    "Only booked or confirmed appointments can be rescheduled (current status: "
                            + appt.getStatus() + ")");
        }
        if (newSlotId.equals(appt.getSlotId())) {
            throw new BusinessRuleException("New slot must be different from the current slot");
        }

        DoctorSlot oldSlot = slotRepository.findForUpdate(appt.getSlotId())
                .orElseThrow(() -> new ResourceNotFoundException("Slot", appt.getSlotId()));
        if (oldSlot.getSlotAt() != null
                && oldSlot.getSlotAt().isBefore(java.time.OffsetDateTime.now())) {
            throw new BusinessRuleException("Cannot reschedule — original slot has already started");
        }

        DoctorSlot newSlot = slotRepository.findForUpdate(newSlotId)
                .orElseThrow(() -> new ResourceNotFoundException("Slot", newSlotId));
        if (!newSlot.getDoctorId().equals(appt.getDoctorId())) {
            throw new BusinessRuleException(
                    "New slot must belong to the same doctor. Cancel and rebook to switch doctors.");
        }
        if (!newSlot.isActive() || newSlot.isBooked()) {
            throw new ConflictException("New slot is already booked or unavailable");
        }
        if (newSlot.getSlotAt() != null
                && newSlot.getSlotAt().isBefore(java.time.OffsetDateTime.now())) {
            throw new BusinessRuleException("New slot is in the past");
        }

        if (redisSlotReservationService != null
                && !redisSlotReservationService.isSlotAvailableForPatient(newSlotId, patientId)) {
            RedisSlotReservationService.HoldMetadata holdMeta =
                    redisSlotReservationService.getHoldMetadata(newSlotId, patientId);
            throw new ConflictException(String.format(
                    "New slot is currently reserved by another patient (expires in %ds). " +
                            "Please choose another slot.",
                    holdMeta.remainingSeconds()));
        }

        oldSlot.setBooked(false);
        slotRepository.save(oldSlot);

        newSlot.setBooked(true);
        slotRepository.save(newSlot);

        appt.setSlotId(newSlot.getId());
        appt.setStatus(AppointmentStatus.BOOKED);
        appt.setRescheduleCount(appt.getRescheduleCount() + 1);
        appt.setLastRescheduledAt(java.time.OffsetDateTime.now());

        String stamp = "[RESCHEDULED #" + appt.getRescheduleCount() + " by patient]";
        appt.setNotes(appt.getNotes() == null ? stamp : stamp + "\n" + appt.getNotes());

        appointmentRepository.save(appt);

        if (redisSlotReservationService != null) {
            redisSlotReservationService.releaseHold(newSlotId, patientId);
        }

        Doctor doctor = doctorRepository.findById(appt.getDoctorId()).orElse(null);
        User patient = userRepository.findById(patientId).orElse(null);
        return toResponse(appt, doctor, newSlot, patient);
    }

    /**
     * Patient books a doctor-recommended follow-up. The doctor must be the same
     * one who saw the original appointment; the new row links back to that
     * original via {@code parent_appointment_id} so clinical continuity is
     * navigable from either end.
     */
    @Transactional
    public AppointmentResponse bookFollowUp(UUID patientId,
                                            UUID originalAppointmentId,
                                            UUID slotId,
                                            com.group6.healthcare.clinic.entity.ConsultationType consultationType) {
        Appointment original = appointmentRepository.findById(originalAppointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", originalAppointmentId));
        if (!original.getPatientId().equals(patientId)) {
            throw new BusinessRuleException("Original appointment belongs to a different patient");
        }
        if (original.getStatus() != AppointmentStatus.COMPLETED) {
            throw new BusinessRuleException(
                    "A follow-up can only be booked from a completed consultation");
        }

        Doctor doctor = doctorRepository.findById(original.getDoctorId())
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", original.getDoctorId()));

        DoctorSlot slot = slotRepository.findForUpdate(slotId)
                .orElseThrow(() -> new ResourceNotFoundException("Slot", slotId));
        if (!slot.getDoctorId().equals(doctor.getId())) {
            throw new BusinessRuleException("Slot does not belong to the recommending doctor");
        }
        if (!slot.isActive() || slot.isBooked()) {
            throw new ConflictException("Slot already booked or unavailable");
        }
        if (slot.getSlotAt() != null
                && slot.getSlotAt().isBefore(java.time.OffsetDateTime.now())) {
            throw new BusinessRuleException("Slot is in the past");
        }
        if (redisSlotReservationService != null
                && !redisSlotReservationService.isSlotAvailableForPatient(slotId, patientId)) {
            RedisSlotReservationService.HoldMetadata holdMeta =
                    redisSlotReservationService.getHoldMetadata(slotId, patientId);
            throw new ConflictException(String.format(
                    "Slot is currently reserved by another patient (expires in %ds).",
                    holdMeta.remainingSeconds()));
        }

        slot.setBooked(true);
        slotRepository.save(slot);

        Urgency urgency = original.getUrgency();
        String complaint = original.getChiefComplaint() == null
                ? "Follow-up visit" : "Follow-up — " + original.getChiefComplaint();

        Appointment followUp = Appointment.builder()
                .patientId(patientId)
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .consultationType(consultationType)
                .urgency(urgency)
                .status(AppointmentStatus.BOOKED)
                .chiefComplaint(complaint)
                .parentAppointmentId(original.getId())
                .notes("[FOLLOW-UP of appointment " + original.getId() + "]")
                .build();
        followUp = appointmentRepository.save(followUp);

        if (redisSlotReservationService != null) {
            redisSlotReservationService.releaseHold(slotId, patientId);
        }

        User patient = userRepository.findById(patientId).orElse(null);
        return toResponse(followUp, doctor, slot, patient);
    }

    @Transactional
    public AppointmentResponse get(UUID appointmentId, UUID patientId) {
        Appointment appt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));
        if (patientId != null && !appt.getPatientId().equals(patientId)) {
            throw new BusinessRuleException("Appointment belongs to a different patient");
        }
        Doctor doctor = doctorRepository.findById(appt.getDoctorId()).orElse(null);
        DoctorSlot slot = slotRepository.findById(appt.getSlotId()).orElse(null);
        User patient = userRepository.findById(appt.getPatientId()).orElse(null);

        // Auto-expire elapsed appointments
        if (appt.getStatus() == AppointmentStatus.BOOKED || appt.getStatus() == AppointmentStatus.CONFIRMED) {
            if (slot != null && slot.getSlotAt() != null && slot.getSlotAt().plusMinutes(45).isBefore(java.time.OffsetDateTime.now())) {
                appt.setStatus(AppointmentStatus.EXPIRED);
                appointmentRepository.save(appt);
            }
        }

        return toResponse(appt, doctor, slot, patient);
    }

    @Transactional(readOnly = true)
    public List<AppointmentResponse> hydrateList(List<Appointment> appointments) {
        return hydrate(appointments, null, null);
    }

    private List<AppointmentResponse> hydrate(List<Appointment> appointments,
                                              UUID forcedPatientId,
                                              UUID forcedDoctorId) {
        if (appointments.isEmpty()) return List.of();

        List<UUID> doctorIds = appointments.stream().map(Appointment::getDoctorId).distinct().toList();
        Map<UUID, Doctor> doctorsById = doctorRepository.findAllById(doctorIds).stream()
                .collect(java.util.stream.Collectors.toMap(Doctor::getId, d -> d));

        List<UUID> slotIds = appointments.stream().map(Appointment::getSlotId).distinct().toList();
        Map<UUID, DoctorSlot> slotsById = slotRepository.findAllById(slotIds).stream()
                .collect(java.util.stream.Collectors.toMap(DoctorSlot::getId, s -> s));

        List<UUID> patientIds = appointments.stream().map(Appointment::getPatientId).distinct().toList();
        Map<UUID, User> patientsById = userRepository.findAllById(patientIds).stream()
                .collect(java.util.stream.Collectors.toMap(User::getId, u -> u));

        // Auto-expire appointments whose scheduled consultation window (+45 mins) has elapsed
        java.time.OffsetDateTime now = java.time.OffsetDateTime.now();
        List<Appointment> modified = new java.util.ArrayList<>();
        for (Appointment a : appointments) {
            if (a.getStatus() == AppointmentStatus.BOOKED || a.getStatus() == AppointmentStatus.CONFIRMED) {
                DoctorSlot s = slotsById.get(a.getSlotId());
                if (s != null && s.getSlotAt() != null && s.getSlotAt().plusMinutes(45).isBefore(now)) {
                    a.setStatus(AppointmentStatus.EXPIRED);
                    modified.add(a);
                }
            }
        }
        if (!modified.isEmpty()) {
            appointmentRepository.saveAll(modified);
        }

        return appointments.stream()
                .map(a -> toResponse(
                        a,
                        doctorsById.get(a.getDoctorId()),
                        slotsById.get(a.getSlotId()),
                        patientsById.get(a.getPatientId())))
                .toList();
    }

    private AppointmentResponse toResponse(Appointment a, Doctor doctor, DoctorSlot slot, User patient) {
        List<AttachmentResponse> attachments = fileStorageService.getAttachmentsForAppointment(a.getId());
        java.time.OffsetDateTime windowStart = a.getOriginalWindowStart() != null
                ? a.getOriginalWindowStart()
                : (slot != null ? slot.getSlotAt() : null);
        java.time.OffsetDateTime windowEnd = a.getOriginalWindowEnd() != null
                ? a.getOriginalWindowEnd()
                : (slot != null ? slot.getSlotAt().plusHours(1) : null);
        int openMinutes = bookingProperties != null ? bookingProperties.getCheckInOpenMinutesBeforeWindow() : 15;
        java.time.OffsetDateTime checkInOpenAt = a.getCheckInOpenAt() != null
                ? a.getCheckInOpenAt()
                : (windowStart != null ? windowStart.minusMinutes(openMinutes) : null);

        QueueStatus effectiveQueueStatus = a.getQueueStatus();
        boolean effectiveEligible = a.isEligibleForWaitingRoom();
        if (effectiveQueueStatus == QueueStatus.SCHEDULED
                && (a.getStatus() == AppointmentStatus.BOOKED || a.getStatus() == AppointmentStatus.CONFIRMED)
                && checkInOpenAt != null
                && !java.time.OffsetDateTime.now().isBefore(checkInOpenAt)) {
            effectiveQueueStatus = QueueStatus.CHECK_IN_OPEN;
            effectiveEligible = true;
        }

        UUID pendingInvitationId = null;
        if (earlyConsultationInvitationRepository != null
                && a.getEarlyInvitationStatus() == EarlyInvitationStatus.PENDING) {
            pendingInvitationId = earlyConsultationInvitationRepository
                    .findByAppointmentIdAndStatus(a.getId(), EarlyInvitationStatus.PENDING)
                    .map(EarlyConsultationInvitation::getId)
                    .orElse(null);
        }

        return new AppointmentResponse(
                a.getId(),
                a.getPatientId(),
                patient != null ? patient.getFullName() : null,
                a.getDoctorId(),
                doctor != null ? doctor.getFullName() : null,
                doctor != null ? doctor.getSpecialty() : null,
                doctor != null ? doctor.getHospital() : null,
                doctor != null ? doctor.getAvatarUrl() : null,
                a.getSlotId(),
                slot != null ? slot.getSlotAt() : null,
                a.getAssessmentId(),
                a.getConsultationType(),
                a.getUrgency(),
                a.getStatus(),
                a.getChiefComplaint(),
                a.getNotes(),
                a.getCreatedAt(),
                a.getUpdatedAt(),
                attachments,
                a.getCancellationReason(),
                a.getCancelledAt(),
                a.getRefundPercentage(),
                a.getRefundAmountPaise(),
                 a.getRescheduleCount(),
                 a.getLastRescheduledAt(),
                 a.getParentAppointmentId(),
                 windowStart,
                 windowEnd,
                 checkInOpenAt,
                 a.getCheckedInAt(), effectiveQueueStatus, a.getClinicalPriority(), effectiveEligible, a.getJoinDeadline(),
                 a.getEarlyInvitationStatus(), pendingInvitationId
         );
    }
}

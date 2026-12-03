package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.core.JsonParser;
import com.fasterxml.jackson.core.JsonToken;
import com.fasterxml.jackson.databind.DeserializationContext;
import com.fasterxml.jackson.databind.JsonDeserializer;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.annotation.JsonDeserialize;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSessionResponse;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.QueueStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.data.redis.core.script.DefaultRedisScript;
import org.springframework.stereotype.Service;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.TransactionDefinition;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.web.client.RestClient;

import java.time.Duration;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Service
public class ConsultationService {

    private static final Logger log = LoggerFactory.getLogger(ConsultationService.class);
    private static final int MAX_SIGNAL_PAYLOAD_CHARS = 65_536;
    private static final long SIGNAL_RETENTION_MS = 120_000L;
    private static final long SIGNAL_TTL_SECONDS = 180L;
    private static final long DIALOGUE_TTL_HOURS = 24L;
    private static final long JOIN_WINDOW_BEFORE_MINUTES = 15L;
    private static final long JOIN_WINDOW_AFTER_MINUTES = 45L;
    private static final String SIGNAL_KEY_PREFIX = "consultation:signals:";
    private static final String SIGNAL_TS_KEY_PREFIX = "consultation:signals:ts:";
    private static final String DIALOGUE_KEY_PREFIX = "consultation:dialogue:";
    private static final String NEXT_SIGNAL_TS_LUA =
            "local now = tonumber(ARGV[1]) " +
            "local last = tonumber(redis.call('get', KEYS[1]) or '0') " +
            "local ts = math.max(now, last + 1) " +
            "redis.call('set', KEYS[1], tostring(ts), 'EX', tonumber(ARGV[2])) " +
            "return ts";
    private static final Set<String> ALLOWED_CLIENT_SIGNAL_TYPES = Set.of(
            "PEER_READY",
            "SDP_OFFER",
            "SDP_ANSWER",
            "OFFER",
            "ANSWER",
            "ICE_CANDIDATE",
            "MEDIA_STATE",
            "CHAT",
            "TRANSCRIPT_CHUNK"
    );
    private static final Set<String> DURABLE_DIALOGUE_TYPES = Set.of("CHAT", "TRANSCRIPT_CHUNK");

    private final ConsultationSessionRepository sessionRepository;
    private final AppointmentRepository appointmentRepository;
    private final DoctorRepository doctorRepository;
    private final DoctorSlotRepository slotRepository;
    private final UserRepository userRepository;
    private RestClient restClient;
    private final ObjectMapper signalObjectMapper = new ObjectMapper();

    @Autowired(required = false)
    private StringRedisTemplate redisTemplate;

    @Autowired(required = false)
    private PlatformTransactionManager transactionManager;

    @Autowired(required = false)
    private UserNotificationService notificationService;

    @Value("${app.ai.service-url:http://localhost:8001}")
    private String aiServiceUrl;

    // Resilient local fallback signaling bus when Redis is offline or unconfigured (e.g. test profile).
    // Empty/expired appointment rooms are automatically evicted so long-running processes do not leak memory.
    private final Map<UUID, List<ConsultationSignalMessage>> signalQueues = new ConcurrentHashMap<>();
    private final Map<UUID, List<ConsultationSignalMessage>> dialogueQueues = new ConcurrentHashMap<>();
    private final ConcurrentHashMap<UUID, Object> sessionCreationLocks = new ConcurrentHashMap<>();
    private final AtomicLong lastSignalTimestamp = new AtomicLong(0);

    public ConsultationService(
            ConsultationSessionRepository sessionRepository,
            AppointmentRepository appointmentRepository,
            DoctorRepository doctorRepository,
            DoctorSlotRepository slotRepository,
            UserRepository userRepository) {
        this.sessionRepository = sessionRepository;
        this.appointmentRepository = appointmentRepository;
        this.doctorRepository = doctorRepository;
        this.slotRepository = slotRepository;
        this.userRepository = userRepository;
        this.restClient = RestClient.builder().build();
    }

    void setRestClient(RestClient restClient) {
        this.restClient = restClient;
    }

    private record ParticipantContext(Appointment appointment, Doctor doctor, boolean isDoctor, boolean isPatient) {}

    /**
     * Verifies that the appointment exists, is a VIDEO consultation, and that the
     * caller is either the assigned patient or the assigned doctor.
     */
    private ParticipantContext authorizeParticipant(UUID appointmentId, UUID requesterId) {
        Appointment appt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));

        if (appt.getConsultationType() != ConsultationType.VIDEO) {
            throw new BusinessRuleException("Appointment " + appointmentId + " is an in-person clinic visit, not a video consultation.");
        }

        Doctor doctor = doctorRepository.findById(appt.getDoctorId())
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", appt.getDoctorId()));
        boolean isDoctor = requesterId != null && doctor.getUserId() != null && doctor.getUserId().equals(requesterId);
        boolean isPatient = requesterId != null && appt.getPatientId().equals(requesterId);

        if (!isDoctor && !isPatient) {
            throw new BusinessRuleException("You are not an authorized participant in this consultation.");
        }
        return new ParticipantContext(appt, doctor, isDoctor, isPatient);
    }

    /**
     * Rejects room initialization, signaling, and completion for cancelled, expired, or no-show appointments,
     * as well as appointments whose scheduled slot + 45 minute window has elapsed.
     */
    private void ensureNotTerminatedOrCancelled(Appointment appt) {
        if (appt.getStatus() == AppointmentStatus.CANCELLED
                || appt.getStatus() == AppointmentStatus.EXPIRED
                || appt.getStatus() == AppointmentStatus.NO_SHOW) {
            throw new BusinessRuleException(
                    "Consultation room is unavailable because this appointment is "
                            + appt.getStatus().name().toLowerCase().replace('_', '-') + "."
            );
        }
        if ((appt.getStatus() == AppointmentStatus.BOOKED || appt.getStatus() == AppointmentStatus.CONFIRMED)
                && appt.getSlotId() != null) {
            DoctorSlot slot = slotRepository.findById(appt.getSlotId()).orElse(null);
            if (slot != null && isSlotElapsed(slot.getSlotAt())) {
                throw new BusinessRuleException(
                        "Consultation room is unavailable because this appointment is expired."
                );
            }
        }
    }

    private static boolean isSlotElapsed(OffsetDateTime slotAt) {
        return slotAt != null && slotAt.plusMinutes(JOIN_WINDOW_AFTER_MINUTES).isBefore(OffsetDateTime.now());
    }

    private void expireAppointmentIfElapsed(Appointment appt, OffsetDateTime slotAt) {
        if ((appt.getStatus() == AppointmentStatus.BOOKED || appt.getStatus() == AppointmentStatus.CONFIRMED)
                && isSlotElapsed(slotAt)) {
            appt.setStatus(AppointmentStatus.EXPIRED);
            if (transactionManager != null) {
                TransactionTemplate tx = new TransactionTemplate(transactionManager);
                tx.setPropagationBehavior(TransactionDefinition.PROPAGATION_REQUIRES_NEW);
                tx.executeWithoutResult(status -> appointmentRepository.saveAndFlush(appt));
            } else {
                appointmentRepository.save(appt);
            }
        }
    }

    private ConsultationSession findOrCreateSession(UUID appointmentId) {
        return sessionRepository.findByAppointmentId(appointmentId)
                .orElseGet(() -> {
                    Object lock = sessionCreationLocks.computeIfAbsent(appointmentId, id -> new Object());
                    try {
                        synchronized (lock) {
                            return sessionRepository.findByAppointmentId(appointmentId)
                                    .orElseGet(() -> createSessionSafely(appointmentId));
                        }
                    } finally {
                        sessionCreationLocks.remove(appointmentId, lock);
                    }
                });
    }

    private ConsultationSession createSessionSafely(UUID appointmentId) {
        String roomId = "pc-room-" + appointmentId;
        ConsultationSession created = null;
        if (transactionManager != null) {
            TransactionTemplate tx = new TransactionTemplate(transactionManager);
            tx.setPropagationBehavior(TransactionDefinition.PROPAGATION_REQUIRES_NEW);
            try {
                created = tx.execute(status -> sessionRepository.saveAndFlush(
                        ConsultationSession.builder()
                                .appointmentId(appointmentId)
                                .roomId(roomId)
                                .status(ConsultationSessionStatus.SCHEDULED)
                                .build()
                ));
            } catch (DataIntegrityViolationException ex) {
                log.debug("Concurrent session creation race resolved for appointment {}", appointmentId);
            }
        } else {
            try {
                created = sessionRepository.saveAndFlush(
                        ConsultationSession.builder()
                                .appointmentId(appointmentId)
                                .roomId(roomId)
                                .status(ConsultationSessionStatus.SCHEDULED)
                                .build()
                );
            } catch (DataIntegrityViolationException ex) {
                log.debug("Concurrent session creation race resolved for appointment {}", appointmentId);
            }
        }
        return (created != null)
                ? created
                : sessionRepository.findByAppointmentId(appointmentId)
                        .orElseThrow(() -> new ResourceNotFoundException("ConsultationSession", appointmentId));
    }

    @Transactional
    public ConsultationSessionResponse getOrCreateSession(UUID appointmentId, UUID requesterId) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        Appointment appt = ctx.appointment();
        Doctor doctor = ctx.doctor();

        DoctorSlot slot = slotRepository.findById(appt.getSlotId())
                .orElseThrow(() -> new ResourceNotFoundException("Slot", appt.getSlotId()));
        OffsetDateTime slotAt = slot.getSlotAt();

        expireAppointmentIfElapsed(appt, slotAt);
        ensureNotTerminatedOrCancelled(appt);

        User patientUser = userRepository.findById(appt.getPatientId()).orElse(null);
        User doctorUser = userRepository.findById(doctor.getUserId()).orElse(null);

        String patientName = patientUser != null ? patientUser.getFullName() : "Patient";
        String doctorName = doctorUser != null ? "Dr. " + doctorUser.getFullName() : "Doctor";

        // If the appointment was already completed (e.g. via dashboard "Mark complete"), do not create
        // a new joinable SCHEDULED session; return a read-only completed view instead.
        if (appt.getStatus() == AppointmentStatus.COMPLETED) {
            ConsultationSession existing = sessionRepository.findByAppointmentId(appointmentId).orElse(null);
            if (existing == null) {
                return new ConsultationSessionResponse(
                        null,
                        appointmentId,
                        "pc-room-" + appointmentId,
                        ConsultationSessionStatus.COMPLETED,
                        false,
                        "This consultation has concluded. The clinical summary is saved below.",
                        slotAt,
                        doctorName,
                        patientName,
                        null,
                        appt.getUpdatedAt(),
                        null,
                        appt.getChiefComplaint(),
                        null,
                        null,
                        null,
                        null,
                        null,
                        appt.getCreatedAt()
                );
            }
            return toResponse(
                    existing,
                    slotAt,
                    doctorName,
                    patientName,
                    false,
                    "This consultation has concluded. The clinical summary is saved below."
            );
        }

        ConsultationSession session = findOrCreateSession(appointmentId);

        OffsetDateTime now = OffsetDateTime.now();

        // Unified activation window across backend & frontend:
        // Room opens 15 mins before slotAt until slotAt + 45 mins (elapsed slots are already rejected above),
        // and requires clinician confirmation (CONFIRMED) unless the doctor explicitly opened/started the room early.
        boolean inWindow = !now.isBefore(slotAt.minusMinutes(JOIN_WINDOW_BEFORE_MINUTES));
        boolean roomAlreadyStarted = session.getStatus() == ConsultationSessionStatus.WAITING
                || session.getStatus() == ConsultationSessionStatus.IN_PROGRESS;
        boolean isConfirmed = appt.getStatus() == AppointmentStatus.CONFIRMED;
        boolean isNotCompleted = session.getStatus() != ConsultationSessionStatus.COMPLETED;
        boolean canJoin = isNotCompleted && (roomAlreadyStarted || (isConfirmed && inWindow));

        String joinMessage;
        if (!isNotCompleted) {
            joinMessage = "This consultation has concluded. The clinical summary is saved below.";
        } else if (canJoin) {
            joinMessage = "Consultation room is active. Click to join the video session.";
        } else if (!isConfirmed && !inWindow) {
            DateTimeFormatter formatter = DateTimeFormatter.ofPattern("h:mm a");
            joinMessage = "Waiting for clinician confirmation. Room unlocks 15 minutes before your scheduled slot ("
                    + slotAt.format(formatter) + ").";
        } else if (!isConfirmed) {
            joinMessage = "Waiting for clinician confirmation before the video consultation can begin.";
        } else {
            DateTimeFormatter formatter = DateTimeFormatter.ofPattern("h:mm a");
            joinMessage = "Room unlocks 15 minutes before your scheduled slot (" + slotAt.format(formatter) + ").";
        }

        return toResponse(session, slotAt, doctorName, patientName, canJoin, joinMessage);
    }

    @Transactional
    public ConsultationSessionResponse startConsultation(UUID appointmentId, UUID requesterId) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        ConsultationSessionResponse current = getOrCreateSession(appointmentId, requesterId);
        if (current.status() == ConsultationSessionStatus.COMPLETED) {
            throw new BusinessRuleException("Consultation has already been completed.");
        }

        Appointment appt = ctx.appointment();
        if (ctx.isPatient()) {
            if (appt.getStatus() == AppointmentStatus.BOOKED) {
                throw new BusinessRuleException(
                        "Waiting for the doctor to confirm this appointment before starting the consultation."
                );
            }
            if (!current.canJoin()) {
                throw new BusinessRuleException(current.joinMessage());
            }
        } else if (appt.getStatus() == AppointmentStatus.BOOKED) {
            // Only the assigned clinician may confirm a BOOKED appointment when starting early
            appt.setStatus(AppointmentStatus.CONFIRMED);
            appointmentRepository.save(appt);
        }

        ConsultationSession session = sessionRepository.findByAppointmentId(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("ConsultationSession", appointmentId));

        if (session.getStatus() == ConsultationSessionStatus.SCHEDULED) {
            session.setStatus(ConsultationSessionStatus.WAITING);
        } else if (session.getStatus() == ConsultationSessionStatus.WAITING) {
            session.setStatus(ConsultationSessionStatus.IN_PROGRESS);
        }

        if (session.getStartedAt() == null) {
            session.setStartedAt(OffsetDateTime.now());
        }

        session = sessionRepository.save(session);

        // Notify patient when the doctor starts the video consultation
        if (notificationService != null) {
            Doctor doc = doctorRepository.findById(appt.getDoctorId()).orElse(null);
            if (doc != null && doc.getUserId().equals(requesterId)) {
                String docName = current.doctorName();
                notificationService.notifyOnce(
                        appt.getPatientId(),
                        NotificationType.CALL_INVITATION,
                        docName + " started your video call",
                        "Your consultation room is active now. Click to join.",
                        "/consultation/" + appointmentId,
                        appointmentId.toString()
                );
            }
        }
        return getOrCreateSession(appointmentId, requesterId);
    }

    @Transactional
    public ConsultationSessionResponse endConsultation(UUID appointmentId, UUID requesterId, ConsultationEndRequest req) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        if (!ctx.isDoctor()) {
            throw new BusinessRuleException("Only the assigned clinician can conclude this consultation and generate the clinical summary.");
        }

        Appointment appt = ctx.appointment();
        ensureNotTerminatedOrCancelled(appt);
        if (appt.getStatus() == AppointmentStatus.COMPLETED) {
            throw new BusinessRuleException("Consultation has already been completed.");
        }

        ConsultationSession session = sessionRepository.findByAppointmentId(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("ConsultationSession", appointmentId));
        if (session.getStatus() == ConsultationSessionStatus.COMPLETED) {
            throw new BusinessRuleException("Consultation session has already concluded.");
        }

        Doctor doctor = ctx.doctor();
        User patient = userRepository.findById(appt.getPatientId()).orElse(null);

        // Build structured clinical summary
        String chiefComplaint = appt.getChiefComplaint();
        if (chiefComplaint == null || chiefComplaint.isBlank()) {
            chiefComplaint = "Routine medical teleconsultation follow-up.";
        }

        String rawTranscript = (req != null && req.transcript() != null) ? req.transcript().trim() : "";
        String doctorNotes = (req != null && req.doctorNotes() != null) ? req.doctorNotes().trim() : "";
        String clinicianObservations = (req != null && req.observations() != null) ? req.observations().trim() : "";
        String clinicianPrescribedActions = (req != null && req.prescribedActions() != null) ? req.prescribedActions().trim() : "";
        String clinicianFollowUp = (req != null && req.followUp() != null) ? req.followUp().trim() : "";

        String patientName = patient != null ? patient.getFullName() : "Patient";
        String doctorName = "Dr. " + doctor.getFullName();

        String transcript = !rawTranscript.isBlank()
                ? rawTranscript
                : buildTranscriptFromDialogue(appointmentId, patientName, doctorName);

        // Attempt LangChain + LangGraph AI Meeting Summarization (passes all clinician inputs so AI preserves them)
        AiSummaryResponse aiSummary = tryGenerateAiSummary(
                patientName,
                doctorName,
                chiefComplaint,
                transcript,
                doctorNotes,
                clinicianObservations,
                clinicianPrescribedActions,
                clinicianFollowUp
        );

        // Strict clinician-first precedence: clinician-entered vitals, advice, actions, and follow-up are never overwritten
        String observations = firstNonBlank(
                clinicianObservations,
                aiSummary != null ? aiSummary.observations() : null,
                "No additional clinical observations recorded."
        );

        String advice = firstNonBlank(
                doctorNotes,
                aiSummary != null ? aiSummary.doctor_advice() : null,
                "Follow guidance discussed during the consultation."
        );

        String actions = firstNonBlank(
                clinicianPrescribedActions,
                aiSummary != null ? aiSummary.prescribed_actions() : null,
                "No specific post-visit actions recorded."
        );

        String followUp = firstNonBlank(
                clinicianFollowUp,
                aiSummary != null ? aiSummary.follow_up() : null,
                "Schedule follow-up if symptoms persist; seek immediate emergency care for urgent warning signs."
        );

        String fallbackComm = buildDeterministicCommunicationSummary(
                patientName,
                doctorName,
                chiefComplaint,
                clinicianObservations,
                doctorNotes,
                clinicianPrescribedActions,
                clinicianFollowUp,
                transcript
        );

        String aiCommunication = null;
        if (aiSummary != null) {
            aiCommunication = firstNonBlank(
                    aiSummary.communication_summary(),
                    aiSummary.condensed_transcript()
            );
        }

        String communicationSummary = firstNonBlank(
                aiCommunication,
                fallbackComm
        );

        session.setStatus(ConsultationSessionStatus.COMPLETED);
        session.setEndedAt(OffsetDateTime.now());
        session.setTranscript(transcript);
        session.setSummaryChiefComplaint(chiefComplaint);
        session.setSummaryCommunication(communicationSummary);
        session.setSummaryObservations(observations);
        session.setSummaryDoctorAdvice(advice);
        session.setSummaryPrescribedActions(actions);
        session.setSummaryFollowUp(followUp);

        sessionRepository.save(session);

        // Advance appointment status while preserving any existing [OVERRIDE ...] / [ACCEPT] audit notes
        appt.setStatus(AppointmentStatus.COMPLETED);
        appt.setQueueStatus(QueueStatus.COMPLETED);
        appt.setEligibleForWaitingRoom(false);
        appointmentRepository.save(appt);

        // Broadcast END_CALL so connected peers immediately transition to summary screen
        enqueueSignal(appointmentId, new ConsultationSignalMessage(
                "END_CALL",
                requesterId,
                "DOCTOR",
                "Consultation completed by clinician",
                System.currentTimeMillis()
        ));
        clearDialogueHistory(appointmentId);

        return getOrCreateSession(appointmentId, requesterId);
    }

    @Transactional(readOnly = true)
    public void pushSignal(UUID appointmentId, ConsultationSignalMessage message) {
        if (message == null || message.senderId() == null) {
            throw new BusinessRuleException("Signal sender is required.");
        }
        if (message.type() == null || message.type().isBlank()) {
            throw new BusinessRuleException("Signal type is required.");
        }
        String normalizedType = message.type().trim().toUpperCase();
        if (!ALLOWED_CLIENT_SIGNAL_TYPES.contains(normalizedType)) {
            throw new BusinessRuleException("Unsupported or restricted signal type: " + message.type());
        }
        if (message.payload() == null) {
            throw new BusinessRuleException("Signal payload is required.");
        }
        if (message.payload().length() > MAX_SIGNAL_PAYLOAD_CHARS) {
            throw new BusinessRuleException("Signal payload exceeds maximum allowed size.");
        }

        ParticipantContext ctx = authorizeParticipant(appointmentId, message.senderId());
        Appointment appt = ctx.appointment();
        ensureNotTerminatedOrCancelled(appt);
        if (appt.getStatus() == AppointmentStatus.COMPLETED) {
            throw new BusinessRuleException("Cannot send signals to a completed consultation.");
        }

        String canonicalRole = ctx.isDoctor() ? "DOCTOR" : "PATIENT";
        ConsultationSignalMessage stamped = enqueueSignal(appointmentId, new ConsultationSignalMessage(
                normalizedType,
                message.senderId(),
                canonicalRole,
                message.payload(),
                message.timestamp()
        ));
        if (DURABLE_DIALOGUE_TYPES.contains(normalizedType)) {
            appendDialogueMessage(appointmentId, stamped);
        }
    }

    private ConsultationSignalMessage enqueueSignal(UUID appointmentId, ConsultationSignalMessage message) {
        long now = System.currentTimeMillis();
        if (redisTemplate != null) {
            try {
                String signalKey = SIGNAL_KEY_PREFIX + appointmentId;
                String tsKey = SIGNAL_TS_KEY_PREFIX + appointmentId;
                DefaultRedisScript<Long> tsScript = new DefaultRedisScript<>(NEXT_SIGNAL_TS_LUA, Long.class);
                Long monotonicTs = redisTemplate.execute(
                        tsScript,
                        Collections.singletonList(tsKey),
                        String.valueOf(now),
                        String.valueOf(SIGNAL_TTL_SECONDS)
                );
                ZSetOperations<String, String> zSet = redisTemplate.opsForZSet();
                if (monotonicTs != null && zSet != null) {
                    ConsultationSignalMessage stamped = new ConsultationSignalMessage(
                            message.type(),
                            message.senderId(),
                            message.senderRole(),
                            message.payload(),
                            monotonicTs
                    );
                    String serialized = signalObjectMapper.writeValueAsString(stamped);
                    long cutoff = monotonicTs - SIGNAL_RETENTION_MS;
                    zSet.removeRangeByScore(signalKey, Double.NEGATIVE_INFINITY, cutoff - 1);
                    zSet.add(signalKey, serialized, monotonicTs);
                    redisTemplate.expire(signalKey, Duration.ofSeconds(SIGNAL_TTL_SECONDS));
                    return stamped;
                }
            } catch (Exception ex) {
                log.debug("[SIGNAL REDIS] Redis signaling push unavailable ({}); falling back to local signal queue.", ex.getMessage());
            }
        }
        return enqueueSignalLocal(appointmentId, message, now);
    }

    private ConsultationSignalMessage enqueueSignalLocal(UUID appointmentId, ConsultationSignalMessage message, long now) {
        long monotonicTs = lastSignalTimestamp.updateAndGet(prev -> Math.max(now, prev + 1));
        ConsultationSignalMessage stamped = new ConsultationSignalMessage(
                message.type(),
                message.senderId(),
                message.senderRole(),
                message.payload(),
                monotonicTs
        );
        long cutoff = monotonicTs - SIGNAL_RETENTION_MS;
        signalQueues.compute(appointmentId, (k, list) -> {
            List<ConsultationSignalMessage> q = (list == null) ? Collections.synchronizedList(new ArrayList<>()) : list;
            synchronized (q) {
                q.removeIf(m -> m.timestamp() < cutoff);
                q.add(stamped);
            }
            return q;
        });
        purgeExpiredLocalQueues(cutoff);
        return stamped;
    }

    private void purgeExpiredLocalQueues(long cutoff) {
        signalQueues.keySet().forEach(roomId ->
                signalQueues.computeIfPresent(roomId, (k, list) -> {
                    synchronized (list) {
                        list.removeIf(m -> m.timestamp() < cutoff);
                        return list.isEmpty() ? null : list;
                    }
                }));
    }

    private void appendDialogueMessage(UUID appointmentId, ConsultationSignalMessage stamped) {
        if (redisTemplate != null) {
            try {
                ZSetOperations<String, String> zSet = redisTemplate.opsForZSet();
                if (zSet != null) {
                    String dialogueKey = DIALOGUE_KEY_PREFIX + appointmentId;
                    String serialized = signalObjectMapper.writeValueAsString(stamped);
                    zSet.add(dialogueKey, serialized, stamped.timestamp());
                    redisTemplate.expire(dialogueKey, Duration.ofHours(DIALOGUE_TTL_HOURS));
                    return;
                }
            } catch (Exception ex) {
                log.debug("[DIALOGUE REDIS] Redis dialogue write unavailable ({}); using local dialogue history.", ex.getMessage());
            }
        }
        dialogueQueues.compute(appointmentId, (k, list) -> {
            List<ConsultationSignalMessage> q = (list == null) ? Collections.synchronizedList(new ArrayList<>()) : list;
            synchronized (q) {
                q.add(stamped);
            }
            return q;
        });
    }

    @Transactional(readOnly = true)
    public List<ConsultationSignalMessage> getDialogueHistory(UUID appointmentId, UUID requesterId) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        ensureNotTerminatedOrCancelled(ctx.appointment());
        return readDurableDialogue(appointmentId);
    }

    private List<ConsultationSignalMessage> readDurableDialogue(UUID appointmentId) {
        if (redisTemplate != null) {
            try {
                ZSetOperations<String, String> zSet = redisTemplate.opsForZSet();
                if (zSet != null) {
                    String dialogueKey = DIALOGUE_KEY_PREFIX + appointmentId;
                    Set<String> raw = zSet.rangeByScore(dialogueKey, 0.0, Double.POSITIVE_INFINITY);
                    if (raw != null) {
                        List<ConsultationSignalMessage> items = new ArrayList<>();
                        for (String entry : raw) {
                            items.add(signalObjectMapper.readValue(entry, ConsultationSignalMessage.class));
                        }
                        items.sort(Comparator.comparingLong(ConsultationSignalMessage::timestamp));
                        return items;
                    }
                }
            } catch (Exception ex) {
                log.debug("[DIALOGUE REDIS] Redis dialogue read unavailable ({}); checking local dialogue history.", ex.getMessage());
            }
        }
        List<ConsultationSignalMessage> q = dialogueQueues.get(appointmentId);
        if (q == null) {
            return List.of();
        }
        synchronized (q) {
            return q.stream()
                    .sorted(Comparator.comparingLong(ConsultationSignalMessage::timestamp))
                    .toList();
        }
    }

    private void clearDialogueHistory(UUID appointmentId) {
        dialogueQueues.remove(appointmentId);
        if (redisTemplate != null) {
            try {
                redisTemplate.delete(DIALOGUE_KEY_PREFIX + appointmentId);
            } catch (Exception ex) {
                log.debug("[DIALOGUE REDIS] Unable to delete dialogue key on completion: {}", ex.getMessage());
            }
        }
    }

    private String buildTranscriptFromDialogue(UUID appointmentId, String patientName, String doctorName) {
        List<ConsultationSignalMessage> entries = readDurableDialogue(appointmentId);
        if (entries.isEmpty()) {
            return "";
        }
        DateTimeFormatter timeFmt = DateTimeFormatter.ofPattern("HH:mm");
        List<String> lines = new ArrayList<>();
        for (ConsultationSignalMessage m : entries) {
            String role = "DOCTOR".equalsIgnoreCase(m.senderRole()) ? "DOCTOR" : "PATIENT";
            String defaultSpeaker = "DOCTOR".equals(role) ? doctorName : patientName;
            String timeStr = Instant.ofEpochMilli(m.timestamp())
                    .atZone(ZoneId.systemDefault())
                    .format(timeFmt);
            String speaker = defaultSpeaker;
            String text = "";
            try {
                JsonNode node = signalObjectMapper.readTree(m.payload());
                if ("TRANSCRIPT_CHUNK".equalsIgnoreCase(m.type())) {
                    if (node.hasNonNull("text")) text = node.get("text").asText("").trim();
                    if (node.hasNonNull("speaker") && !node.get("speaker").asText("").isBlank()) {
                        speaker = node.get("speaker").asText();
                    }
                    if (node.hasNonNull("time") && !node.get("time").asText("").isBlank()) {
                        timeStr = node.get("time").asText();
                    }
                } else {
                    if (node.hasNonNull("text")) text = node.get("text").asText("").trim();
                    if (node.hasNonNull("sender") && !node.get("sender").asText("").isBlank()) {
                        speaker = node.get("sender").asText();
                    }
                }
            } catch (Exception ex) {
                text = m.payload() != null ? m.payload().trim() : "";
            }
            if (!text.isBlank()) {
                lines.add("[" + timeStr + "] " + speaker + " (" + role + "): " + text);
            }
        }
        return String.join("\n", lines);
    }

    private static String firstNonBlank(String... candidates) {
        for (String candidate : candidates) {
            if (candidate != null && !candidate.isBlank()) {
                return candidate.trim();
            }
        }
        return null;
    }

    private static final Pattern DIALOGUE_LINE_PATTERN =
            Pattern.compile("^\\s*(?:\\[\\d{1,2}:\\d{2}(?::\\d{2})?]\\s*)?(?:([^:()\\n]+?)\\s*\\((DOCTOR|PATIENT)\\)\\s*:\\s*)?(.+)$", Pattern.CASE_INSENSITIVE);
    private static final Set<String> DIALOGUE_FILLER_PHRASES = Set.of(
            "um", "uh", "hmm", "hm", "ok", "okay", "hello", "hi", "hey",
            "hello doctor", "hi doctor", "can you hear me", "am i audible",
            "you are muted", "youre muted", "one second", "one moment", "testing", "test"
    );

    private static List<String> condenseDialoguePoints(String transcript) {
        if (transcript == null || transcript.isBlank()) {
            return List.of();
        }
        Set<String> seenNormalized = new LinkedHashSet<>();
        List<String> points = new ArrayList<>();
        for (String rawLine : transcript.replace("\r\n", "\n").split("\n")) {
            String trimmed = rawLine.trim();
            if (trimmed.isBlank()) continue;
            Matcher m = DIALOGUE_LINE_PATTERN.matcher(trimmed);
            m.matches();
            String speaker = m.group(1) != null ? m.group(1).trim() : "";
            String role = m.group(2) != null ? m.group(2).trim().toUpperCase(Locale.ENGLISH) : "";
            String utterance = m.group(3).trim();

            String normalized = utterance.toLowerCase(Locale.ENGLISH).replaceAll("[^\\w\\s]", "").trim();
            if (normalized.isBlank() || DIALOGUE_FILLER_PHRASES.contains(normalized)) continue;
            if (!seenNormalized.add(normalized)) continue;

            String compact = utterance.length() > 140 ? utterance.substring(0, 137) + "..." : utterance;
            String formatted = !speaker.isBlank()
                    ? speaker + " (" + role + "): " + compact
                    : compact;
            points.add(formatted);
            if (points.size() >= 4) break;
        }
        return points;
    }

    private static String buildDeterministicCommunicationSummary(
            String patientName,
            String doctorName,
            String chiefComplaint,
            String observations,
            String doctorNotes,
            String prescribedActions,
            String followUp,
            String transcript) {
        StringBuilder sb = new StringBuilder();
        sb.append("Video telehealth consultation conducted between ")
                .append(patientName)
                .append(" and ")
                .append(doctorName)
                .append(" regarding '")
                .append(chiefComplaint)
                .append("'.");
        if (observations != null && !observations.isBlank()) {
            sb.append(" Recorded observations: ").append(observations);
        }
        if (doctorNotes != null && !doctorNotes.isBlank()) {
            sb.append(" Clinician advice: ").append(doctorNotes);
        }
        if (prescribedActions != null && !prescribedActions.isBlank()) {
            sb.append(" Prescribed actions: ").append(prescribedActions);
        }
        if (followUp != null && !followUp.isBlank()) {
            sb.append(" Follow-up plan: ").append(followUp);
        }
        List<String> dialoguePoints = condenseDialoguePoints(transcript);
        if (!dialoguePoints.isEmpty()) {
            sb.append("\n\nKey Takeaways:");
            for (String point : dialoguePoints) {
                sb.append("\n• ").append(point);
            }
        }
        return sb.toString();
    }

    @Transactional(readOnly = true)
    public List<ConsultationSignalMessage> pollSignals(UUID appointmentId, UUID requesterId, long since) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        ensureNotTerminatedOrCancelled(ctx.appointment());

        if (redisTemplate != null) {
            try {
                ZSetOperations<String, String> zSet = redisTemplate.opsForZSet();
                if (zSet != null) {
                    String signalKey = SIGNAL_KEY_PREFIX + appointmentId;
                    double minScore = Math.max(0L, since) + 1.0;
                    Set<String> raw = zSet.rangeByScore(signalKey, minScore, Double.POSITIVE_INFINITY);
                    if (raw != null) {
                        List<ConsultationSignalMessage> messages = new ArrayList<>();
                        for (String entry : raw) {
                            ConsultationSignalMessage msg = signalObjectMapper.readValue(entry, ConsultationSignalMessage.class);
                            if (msg.timestamp() > since && !requesterId.equals(msg.senderId())) {
                                messages.add(msg);
                            }
                        }
                        return messages;
                    }
                }
            } catch (Exception ex) {
                log.debug("[SIGNAL REDIS] Redis signaling poll unavailable ({}); falling back to local signal queue.", ex.getMessage());
            }
        }

        return pollSignalsLocal(appointmentId, requesterId, since);
    }

    private List<ConsultationSignalMessage> pollSignalsLocal(UUID appointmentId, UUID requesterId, long since) {
        long cutoff = System.currentTimeMillis() - SIGNAL_RETENTION_MS;
        List<ConsultationSignalMessage> matches = new ArrayList<>();
        signalQueues.computeIfPresent(appointmentId, (k, q) -> {
            synchronized (q) {
                q.removeIf(m -> m.timestamp() < cutoff);
                if (q.isEmpty()) {
                    return null;
                }
                for (ConsultationSignalMessage m : q) {
                    if (m.timestamp() > since && !requesterId.equals(m.senderId())) {
                        matches.add(m);
                    }
                }
                return q;
            }
        });
        return matches;
    }

    private ConsultationSessionResponse toResponse(
            ConsultationSession s,
            OffsetDateTime slotAt,
            String doctorName,
            String patientName,
            boolean canJoin,
            String joinMessage) {
        return new ConsultationSessionResponse(
                s.getId(),
                s.getAppointmentId(),
                s.getRoomId(),
                s.getStatus(),
                canJoin,
                joinMessage,
                slotAt,
                doctorName,
                patientName,
                s.getStartedAt(),
                s.getEndedAt(),
                s.getTranscript(),
                s.getSummaryChiefComplaint(),
                s.getSummaryCommunication(),
                s.getSummaryObservations(),
                s.getSummaryDoctorAdvice(),
                s.getSummaryPrescribedActions(),
                s.getSummaryFollowUp(),
                s.getCreatedAt()
        );
    }

    private record AiSummaryPayload(
            String patient_name,
            String doctor_name,
            String chief_complaint,
            String transcript,
            String doctor_notes,
            String observations,
            String prescribed_actions,
            String follow_up
    ) {}

    static final class FlexibleStringOrListDeserializer extends JsonDeserializer<String> {
        @Override
        public String deserialize(JsonParser p, DeserializationContext ctxt) throws java.io.IOException {
            if (p.currentToken() == JsonToken.START_ARRAY) {
                List<String> items = new ArrayList<>();
                while (p.nextToken() != JsonToken.END_ARRAY) {
                    String val = p.getValueAsString();
                    if (val != null && !val.isBlank()) {
                        items.add(val.trim());
                    }
                }
                return String.join("; ", items);
            }
            if (p.currentToken() == JsonToken.VALUE_NULL) {
                return null;
            }
            return p.getValueAsString();
        }
    }

    public record AiSummaryResponse(
            String chief_complaint,
            String communication_summary,
            String observations,
            String doctor_advice,
            @JsonDeserialize(using = FlexibleStringOrListDeserializer.class)
            String prescribed_actions,
            String follow_up,
            String safety_disclaimer,
            String condensed_transcript,
            List<String> key_points
    ) {}

    private AiSummaryResponse tryGenerateAiSummary(
            String patientName,
            String doctorName,
            String chiefComplaint,
            String transcript,
            String doctorNotes,
            String observations,
            String prescribedActions,
            String followUp) {
        if (aiServiceUrl == null || aiServiceUrl.isBlank()) {
            return null;
        }
        try {
            String targetUri = aiServiceUrl.replaceAll("/$", "") + "/summarize-consultation";
            log.info("Requesting LangGraph consultation summary from: {}", targetUri);
            return restClient.post()
                    .uri(targetUri)
                    .body(new AiSummaryPayload(
                            patientName,
                            doctorName,
                            chiefComplaint,
                            transcript,
                            doctorNotes,
                            observations,
                            prescribedActions,
                            followUp
                    ))
                    .retrieve()
                    .body(AiSummaryResponse.class);
        } catch (Exception ex) {
            log.warn("AI meeting summarization fallback invoked ({}: {})", ex.getClass().getSimpleName(), ex.getMessage());
            return null;
        }
    }
}

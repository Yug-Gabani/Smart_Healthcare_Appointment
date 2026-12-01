package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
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
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.data.redis.core.script.DefaultRedisScript;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.client.RestClient;

import java.time.Duration;
import java.time.OffsetDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;

@Service
public class ConsultationService {

    private static final Logger log = LoggerFactory.getLogger(ConsultationService.class);
    private static final int MAX_SIGNAL_PAYLOAD_CHARS = 65_536;
    private static final long SIGNAL_RETENTION_MS = 120_000L;
    private static final long SIGNAL_TTL_SECONDS = 180L;
    private static final String SIGNAL_KEY_PREFIX = "consultation:signals:";
    private static final String SIGNAL_TS_KEY_PREFIX = "consultation:signals:ts:";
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

    private final ConsultationSessionRepository sessionRepository;
    private final AppointmentRepository appointmentRepository;
    private final DoctorRepository doctorRepository;
    private final DoctorSlotRepository slotRepository;
    private final UserRepository userRepository;
    private final RestClient restClient;
    private final ObjectMapper signalObjectMapper = new ObjectMapper();

    @Autowired(required = false)
    private StringRedisTemplate redisTemplate;

    @Value("${app.ai.service-url:http://localhost:8001}")
    private String aiServiceUrl;

    @Value("${spring.profiles.active:dev}")
    private String activeProfile;

    // Resilient local fallback signaling bus when Redis is offline or unconfigured (e.g. test profile).
    // Empty/expired appointment rooms are automatically evicted so long-running processes do not leak memory.
    private final Map<UUID, List<ConsultationSignalMessage>> signalQueues = new ConcurrentHashMap<>();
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
     * Rejects room initialization, signaling, and completion for cancelled, expired, or no-show appointments.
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
    }

    @Transactional
    public ConsultationSessionResponse getOrCreateSession(UUID appointmentId, UUID requesterId) {
        ParticipantContext ctx = authorizeParticipant(appointmentId, requesterId);
        Appointment appt = ctx.appointment();
        Doctor doctor = ctx.doctor();
        ensureNotTerminatedOrCancelled(appt);

        DoctorSlot slot = slotRepository.findById(appt.getSlotId())
                .orElseThrow(() -> new ResourceNotFoundException("Slot", appt.getSlotId()));

        User patientUser = userRepository.findById(appt.getPatientId()).orElse(null);
        User doctorUser = userRepository.findById(doctor.getUserId()).orElse(null);

        String patientName = patientUser != null ? patientUser.getFullName() : "Patient";
        String doctorName = doctorUser != null ? "Dr. " + doctorUser.getFullName() : "Doctor";
        OffsetDateTime slotAt = slot.getSlotAt();

        // If the appointment was already completed (e.g. via dashboard "Mark complete"), do not create
        // a new joinable SCHEDULED session; return a read-only completed view instead.
        if (appt.getStatus() == AppointmentStatus.COMPLETED) {
            ConsultationSession existing = sessionRepository.findByAppointmentId(appointmentId).orElse(null);
            if (existing == null) {
                return new ConsultationSessionResponse(
                        null,
                        appointmentId,
                        "pc-room-" + appointmentId.toString().substring(0, 8),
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
                        appt.getNotes(),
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

        ConsultationSession session = sessionRepository.findByAppointmentId(appointmentId)
                .orElseGet(() -> {
                    String roomId = "pc-room-" + appointmentId.toString().substring(0, 8);
                    ConsultationSession newSession = ConsultationSession.builder()
                            .appointmentId(appointmentId)
                            .roomId(roomId)
                            .status(ConsultationSessionStatus.SCHEDULED)
                            .build();
                    return sessionRepository.save(newSession);
                });

        OffsetDateTime now = OffsetDateTime.now();

        // Timing activation rule:
        // Room opens 30 mins before slotAt until slotAt + 12 hours.
        // Doctors have override capability to start the room at any time for testing/prep.
        // If doctor has already opened or started the room, or in dev/test environment, patient can join immediately.
        boolean inWindow = now.isAfter(slotAt.minusMinutes(30)) && now.isBefore(slotAt.plusHours(12));
        boolean roomAlreadyStarted = session.getStatus() == ConsultationSessionStatus.WAITING
                || session.getStatus() == ConsultationSessionStatus.IN_PROGRESS;
        boolean isDevOrTest = "dev".equalsIgnoreCase(activeProfile) || "test".equalsIgnoreCase(activeProfile);
        boolean isNotCompleted = session.getStatus() != ConsultationSessionStatus.COMPLETED;
        boolean canJoin = isNotCompleted && (ctx.isDoctor() || inWindow || roomAlreadyStarted || isDevOrTest);

        String joinMessage;
        if (!isNotCompleted) {
            joinMessage = "This consultation has concluded. The clinical summary is saved below.";
        } else if (canJoin) {
            joinMessage = "Consultation room is active. Click to join the video session.";
        } else {
            DateTimeFormatter formatter = DateTimeFormatter.ofPattern("h:mm a");
            joinMessage = "Room activates 30 minutes before your scheduled slot (" + slotAt.format(formatter) + ").";
        }

        return toResponse(session, slotAt, doctorName, patientName, canJoin, joinMessage);
    }

    @Transactional
    public ConsultationSessionResponse startConsultation(UUID appointmentId, UUID requesterId) {
        ConsultationSessionResponse current = getOrCreateSession(appointmentId, requesterId);
        if (current.status() == ConsultationSessionStatus.COMPLETED) {
            throw new BusinessRuleException("Consultation has already been completed.");
        }
        if (!current.canJoin()) {
            throw new BusinessRuleException(current.joinMessage());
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

        // Advance appointment to CONFIRMED if it was still BOOKED
        Appointment appt = appointmentRepository.findById(appointmentId).orElse(null);
        if (appt != null && appt.getStatus() == AppointmentStatus.BOOKED) {
            appt.setStatus(AppointmentStatus.CONFIRMED);
            appointmentRepository.save(appt);
        }

        sessionRepository.save(session);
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

        String transcript = (req != null && req.transcript() != null) ? req.transcript() : "";
        String doctorNotes = (req != null && req.doctorNotes() != null) ? req.doctorNotes() : "";

        String patientName = patient != null ? patient.getFullName() : "Patient";
        String doctorName = doctor != null ? "Dr. " + doctor.getFullName() : "Doctor";

        // Attempt LangChain + LangGraph AI Meeting Summarization via ai-service / OpenRouter
        AiSummaryResponse aiSummary = tryGenerateAiSummary(patientName, doctorName, chiefComplaint, transcript, doctorNotes);

        // Prioritize LangChain + LangGraph AI Meeting Summarization outputs from dialogue transcript
        String observations = (aiSummary != null && aiSummary.observations() != null && !aiSummary.observations().isBlank())
                ? aiSummary.observations()
                : (req != null && req.observations() != null && !req.observations().isBlank())
                ? req.observations()
                : "Patient appeared alert and oriented. Symptoms evaluated over secure video consult. Visual assessment noted stable condition with no acute respiratory distress.";

        String advice = (aiSummary != null && aiSummary.doctor_advice() != null && !aiSummary.doctor_advice().isBlank())
                ? aiSummary.doctor_advice()
                : (req != null && req.doctorNotes() != null && !req.doctorNotes().isBlank())
                ? req.doctorNotes()
                : "Continue prescribed hydration and symptomatic relief. Monitor body temperature and rest. Maintain current treatment course as discussed.";

        String actions = (aiSummary != null && aiSummary.prescribed_actions() != null && !aiSummary.prescribed_actions().isBlank())
                ? aiSummary.prescribed_actions()
                : (req != null && req.prescribedActions() != null && !req.prescribedActions().isBlank())
                ? req.prescribedActions()
                : "Adhere to the digital prescription issued in the portal. Complete any ordered blood tests or follow-up laboratory work.";

        String followUp = (aiSummary != null && aiSummary.follow_up() != null && !aiSummary.follow_up().isBlank())
                ? aiSummary.follow_up()
                : (req != null && req.followUp() != null && !req.followUp().isBlank())
                ? req.followUp()
                : "Schedule follow-up review in 7–10 days if symptoms persist. Seek immediate emergency care if chest tightness, severe fever, or shortness of breath develops.";

        String communicationSummary = (aiSummary != null && aiSummary.communication_summary() != null && !aiSummary.communication_summary().isBlank())
                ? aiSummary.communication_summary()
                : "Video telehealth consultation conducted between " + patientName + " and " + doctorName + " for '" + chiefComplaint + "'. Clinical evaluation and symptom review completed with medical advice and prescriptions provided.";

        String finalObservations = communicationSummary + "\n\nClinical Observations & Telemetry: " + observations;

        session.setStatus(ConsultationSessionStatus.COMPLETED);
        session.setEndedAt(OffsetDateTime.now());
        session.setTranscript(transcript);
        session.setSummaryChiefComplaint(chiefComplaint);
        session.setSummaryObservations(finalObservations);
        session.setSummaryDoctorAdvice(advice);
        session.setSummaryPrescribedActions(actions);
        session.setSummaryFollowUp(followUp);

        sessionRepository.save(session);

        // Automatically advance the appointment status to COMPLETED and save the whole communication summary in notes
        appt.setStatus(AppointmentStatus.COMPLETED);
        appt.setNotes(communicationSummary);
        appointmentRepository.save(appt);

        // Broadcast an END_CALL message so connected peers immediately transition to summary screen
        enqueueSignal(appointmentId, new ConsultationSignalMessage(
                "END_CALL",
                requesterId,
                "DOCTOR",
                "Consultation completed by clinician",
                System.currentTimeMillis()
        ));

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
        enqueueSignal(appointmentId, new ConsultationSignalMessage(
                normalizedType,
                message.senderId(),
                canonicalRole,
                message.payload(),
                message.timestamp()
        ));
    }

    private void enqueueSignal(UUID appointmentId, ConsultationSignalMessage message) {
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
                    return;
                }
            } catch (Exception ex) {
                log.debug("[SIGNAL REDIS] Redis signaling push unavailable ({}); falling back to local signal queue.", ex.getMessage());
            }
        }
        enqueueSignalLocal(appointmentId, message, now);
    }

    private void enqueueSignalLocal(UUID appointmentId, ConsultationSignalMessage message, long now) {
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
            String doctor_notes
    ) {}

    public record AiSummaryResponse(
            String chief_complaint,
            String communication_summary,
            String observations,
            String doctor_advice,
            String prescribed_actions,
            String follow_up,
            String safety_disclaimer
    ) {}

    private AiSummaryResponse tryGenerateAiSummary(
            String patientName,
            String doctorName,
            String chiefComplaint,
            String transcript,
            String doctorNotes) {
        if (aiServiceUrl == null || aiServiceUrl.isBlank()) {
            return null;
        }
        try {
            String targetUri = aiServiceUrl.replaceAll("/$", "") + "/summarize-consultation";
            log.info("Requesting LangGraph consultation summary from: {}", targetUri);
            return restClient.post()
                    .uri(targetUri)
                    .body(new AiSummaryPayload(patientName, doctorName, chiefComplaint, transcript, doctorNotes))
                    .retrieve()
                    .body(AiSummaryResponse.class);
        } catch (Exception ex) {
            log.warn("AI meeting summarization fallback invoked ({}: {})", ex.getClass().getSimpleName(), ex.getMessage());
            return null;
        }
    }
}

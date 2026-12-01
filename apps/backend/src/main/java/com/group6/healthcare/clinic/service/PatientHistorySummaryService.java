package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.dto.PatientHistorySummaryResponse;
import com.group6.healthcare.clinic.dto.PatientHistorySummaryResponse.PastVisitDto;
import com.group6.healthcare.clinic.dto.PatientHistorySummaryResponse.QuestionnaireResponseDto;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.client.RestClient;

import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.time.Period;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.function.Function;
import java.util.stream.Collectors;

/**
 * Compiles a patient's historical visits, prescriptions, and pre-visit triage
 * questionnaires and produces a plain-language clinician briefing (FR-07 / FR-15).
 */
@Service
@Transactional(readOnly = true)
public class PatientHistorySummaryService {

    private static final Logger log = LoggerFactory.getLogger(PatientHistorySummaryService.class);
    private static final String ADVISORY_DISCLAIMER =
            "Advisory AI summary of historical records for clinician review only — never a diagnosis.";
    private static final DateTimeFormatter SHORT_DATE_FMT =
            DateTimeFormatter.ofPattern("dd MMM yyyy", Locale.ENGLISH);

    private final AppointmentRepository appointmentRepository;
    private final DoctorRepository doctorRepository;
    private final DoctorSlotRepository slotRepository;
    private final UserRepository userRepository;
    private final TriageAssessmentRepository triageRepository;
    private final ConsultationSessionRepository consultationSessionRepository;
    private final PrescriptionRepository prescriptionRepository;
    private final PrescriptionItemRepository prescriptionItemRepository;
    private final ObjectMapper objectMapper;
    private final RestClient restClient;

    @Value("${app.ai.service-url:http://localhost:8001}")
    private String aiServiceUrl;

    public PatientHistorySummaryService(
            AppointmentRepository appointmentRepository,
            DoctorRepository doctorRepository,
            DoctorSlotRepository slotRepository,
            UserRepository userRepository,
            TriageAssessmentRepository triageRepository,
            ConsultationSessionRepository consultationSessionRepository,
            PrescriptionRepository prescriptionRepository,
            PrescriptionItemRepository prescriptionItemRepository,
            ObjectMapper objectMapper) {
        this.appointmentRepository = appointmentRepository;
        this.doctorRepository = doctorRepository;
        this.slotRepository = slotRepository;
        this.userRepository = userRepository;
        this.triageRepository = triageRepository;
        this.consultationSessionRepository = consultationSessionRepository;
        this.prescriptionRepository = prescriptionRepository;
        this.prescriptionItemRepository = prescriptionItemRepository;
        this.objectMapper = objectMapper;
        this.restClient = RestClient.builder().build();
    }

    public PatientHistorySummaryResponse getPreVisitSummary(UUID doctorUserId, UUID appointmentId) {
        Appointment currentAppt = appointmentRepository.findById(appointmentId)
                .orElseThrow(() -> new ResourceNotFoundException("Appointment", appointmentId));

        Doctor assignedDoctor = doctorRepository.findById(currentAppt.getDoctorId())
                .orElseThrow(() -> new ResourceNotFoundException("Doctor", currentAppt.getDoctorId()));

        if (!assignedDoctor.getUserId().equals(doctorUserId)) {
            throw new BusinessRuleException("You are not authorized to view this patient's history for this appointment.");
        }

        UUID patientId = currentAppt.getPatientId();
        User patient = userRepository.findById(patientId).orElse(null);

        String patientName = patient != null ? patient.getFullName() : "Patient";
        Integer age = (patient != null && patient.getDateOfBirth() != null)
                ? Math.max(0, Period.between(patient.getDateOfBirth(), LocalDate.now()).getYears())
                : null;
        String gender = patient != null ? patient.getGender() : null;
        String bloodGroup = patient != null ? patient.getBloodGroup() : null;
        String allergies = patient != null ? patient.getAllergies() : null;
        String conditions = patient != null ? patient.getConditions() : null;

        // 1. Load past visits (other appointments for this patient, newest first, limit 10)
        List<Appointment> priorAppointments = appointmentRepository.findByPatientIdOrderByCreatedAtDesc(patientId)
                .stream()
                .filter(a -> !a.getId().equals(appointmentId))
                .limit(10)
                .toList();

        Set<UUID> priorApptIds = priorAppointments.stream().map(Appointment::getId).collect(Collectors.toSet());
        Set<UUID> priorDocIds = priorAppointments.stream().map(Appointment::getDoctorId).collect(Collectors.toSet());
        Set<UUID> priorSlotIds = priorAppointments.stream().map(Appointment::getSlotId).collect(Collectors.toSet());

        Map<UUID, Doctor> doctorMap = priorDocIds.isEmpty()
                ? Map.of()
                : doctorRepository.findAllById(priorDocIds).stream()
                        .collect(Collectors.toMap(Doctor::getId, Function.identity()));
        Map<UUID, DoctorSlot> slotMap = priorSlotIds.isEmpty()
                ? Map.of()
                : slotRepository.findAllById(priorSlotIds).stream()
                        .collect(Collectors.toMap(DoctorSlot::getId, Function.identity()));
        Map<UUID, ConsultationSession> sessionMap = priorApptIds.isEmpty()
                ? Map.of()
                : consultationSessionRepository.findByAppointmentIdIn(priorApptIds).stream()
                        .collect(Collectors.toMap(ConsultationSession::getAppointmentId, Function.identity(), (a, b) -> a));

        Map<UUID, List<Prescription>> rxByAppt = prescriptionRepository.findByPatientIdOrderByCreatedAtDesc(patientId)
                .stream()
                .filter(rx -> rx.getStatus() != PrescriptionStatus.VOIDED)
                .collect(Collectors.groupingBy(Prescription::getAppointmentId));

        List<PastVisitDto> pastVisits = new ArrayList<>();
        for (Appointment prev : priorAppointments) {
            Doctor doc = doctorMap.get(prev.getDoctorId());
            DoctorSlot slot = slotMap.get(prev.getSlotId());
            ConsultationSession sess = sessionMap.get(prev.getId());

            List<String> meds = new ArrayList<>();
            for (Prescription rx : rxByAppt.getOrDefault(prev.getId(), List.of())) {
                for (PrescriptionItem item : prescriptionItemRepository.findByPrescriptionIdOrderByPositionAsc(rx.getId())) {
                    String desc = item.getDrugName()
                            + (item.getDose() != null && !item.getDose().isBlank() ? " " + item.getDose() : "");
                    meds.add(desc.trim());
                }
            }

            OffsetDateTime visitedAt = (slot != null && slot.getSlotAt() != null)
                    ? slot.getSlotAt()
                    : prev.getCreatedAt();
            String advice = (sess != null && sess.getSummaryDoctorAdvice() != null && !sess.getSummaryDoctorAdvice().isBlank())
                    ? sess.getSummaryDoctorAdvice()
                    : null;

            pastVisits.add(new PastVisitDto(
                    prev.getId(),
                    visitedAt,
                    doc != null ? doc.getFullName() : "Doctor",
                    doc != null && doc.getSpecialty() != null ? doc.getSpecialty() : "General",
                    prev.getConsultationType() != null ? prev.getConsultationType().name() : "IN_PERSON",
                    prev.getStatus() != null ? prev.getStatus().name() : "BOOKED",
                    prev.getChiefComplaint(),
                    prev.getNotes(),
                    advice,
                    meds
            ));
        }

        // 2. Load patient triage questionnaires (newest first, limit 10, prioritizing linked assessment)
        List<TriageAssessment> rawAssessments = triageRepository.findByPatientIdOrderByCreatedAtDesc(patientId);
        List<TriageAssessment> orderedAssessments = new ArrayList<>();
        if (currentAppt.getAssessmentId() != null) {
            rawAssessments.stream()
                    .filter(t -> t.getId().equals(currentAppt.getAssessmentId()))
                    .findFirst()
                    .ifPresent(orderedAssessments::add);
        }
        for (TriageAssessment t : rawAssessments) {
            if (orderedAssessments.size() >= 10) break;
            if (orderedAssessments.stream().noneMatch(existing -> existing.getId().equals(t.getId()))) {
                orderedAssessments.add(t);
            }
        }

        List<QuestionnaireResponseDto> questionnaires = orderedAssessments.stream()
                .map(t -> new QuestionnaireResponseDto(
                        t.getId(),
                        t.getCreatedAt(),
                        t.getChiefComplaint(),
                        parseSymptoms(t.getSymptomsJson()),
                        t.getDurationDays(),
                        t.getPainLevel(),
                        t.isFever(),
                        t.isChestPain(),
                        t.isShortnessOfBreath(),
                        t.getUrgency() != null ? t.getUrgency().name() : "ROUTINE",
                        t.getRationale()
                ))
                .toList();

        // 3. Request AI plain-language summary (with deterministic fallback)
        AiSummaryResult ai = tryAiHistorySummary(
                patientName, age, gender, bloodGroup, allergies, conditions,
                currentAppt.getChiefComplaint(), pastVisits, questionnaires
        );
        if (ai == null) {
            ai = buildDeterministicSummary(
                    patientName, age, gender, allergies, conditions, pastVisits, questionnaires
            );
        }

        return new PatientHistorySummaryResponse(
                appointmentId,
                patientId,
                patientName,
                age,
                gender,
                bloodGroup,
                allergies,
                conditions,
                ai.plainLanguageSummary(),
                ai.keyHighlights(),
                ai.aiPowered(),
                ai.disclaimer(),
                pastVisits,
                questionnaires
        );
    }

    private List<String> parseSymptoms(String json) {
        if (json == null || json.isBlank()) return List.of();
        try {
            return objectMapper.readValue(json, new TypeReference<>() {});
        } catch (Exception e) {
            return List.of();
        }
    }

    private AiSummaryResult tryAiHistorySummary(
            String patientName,
            Integer age,
            String gender,
            String bloodGroup,
            String allergies,
            String conditions,
            String currentComplaint,
            List<PastVisitDto> pastVisits,
            List<QuestionnaireResponseDto> questionnaires) {
        if (aiServiceUrl == null || aiServiceUrl.isBlank()) {
            return null;
        }
        try {
            List<AiPastVisitPayload> visitPayloads = pastVisits.stream()
                    .map(v -> new AiPastVisitPayload(
                            v.visitedAt() != null ? v.visitedAt().format(SHORT_DATE_FMT) : "",
                            v.doctorName(),
                            v.specialty(),
                            v.consultationType(),
                            v.status(),
                            v.chiefComplaint() != null ? v.chiefComplaint() : "",
                            v.notes() != null ? v.notes() : "",
                            v.summaryAdvice() != null ? v.summaryAdvice() : "",
                            v.prescribedMedications()
                    ))
                    .toList();

            List<AiQuestionnairePayload> questPayloads = questionnaires.stream()
                    .map(q -> new AiQuestionnairePayload(
                            q.submittedAt() != null ? q.submittedAt().format(SHORT_DATE_FMT) : "",
                            q.chiefComplaint(),
                            q.symptoms(),
                            q.durationDays(),
                            q.painLevel(),
                            q.fever(),
                            q.chestPain(),
                            q.shortnessOfBreath(),
                            q.urgency(),
                            q.rationale()
                    ))
                    .toList();

            String uri = aiServiceUrl.replaceAll("/$", "") + "/summarize-patient-history";
            AiHistoryResponsePayload resp = restClient.post()
                    .uri(uri)
                    .body(new AiHistoryRequestPayload(
                            patientName, age, gender, bloodGroup, allergies, conditions,
                            currentComplaint, visitPayloads, questPayloads
                    ))
                    .retrieve()
                    .body(AiHistoryResponsePayload.class);

            if (resp != null && resp.plain_language_summary() != null && !resp.plain_language_summary().isBlank()) {
                return new AiSummaryResult(
                        resp.plain_language_summary(),
                        resp.key_highlights() != null ? resp.key_highlights() : List.of(),
                        Boolean.TRUE.equals(resp.ai_powered()),
                        resp.disclaimer() != null && !resp.disclaimer().isBlank() ? resp.disclaimer() : ADVISORY_DISCLAIMER
                );
            }
        } catch (Exception ex) {
            log.warn("AI patient history summary unavailable ({}); falling back to deterministic summary",
                    ex.getClass().getSimpleName());
        }
        return null;
    }

    private AiSummaryResult buildDeterministicSummary(
            String patientName,
            Integer age,
            String gender,
            String allergies,
            String conditions,
            List<PastVisitDto> pastVisits,
            List<QuestionnaireResponseDto> questionnaires) {
        List<String> sentences = new ArrayList<>();
        Set<String> highlights = new LinkedHashSet<>();

        StringBuilder demo = new StringBuilder();
        if (age != null) demo.append(age).append("-year-old ");
        if (gender != null && !gender.isBlank() && !"PREFER_NOT_TO_SAY".equalsIgnoreCase(gender)) {
            demo.append(gender.toLowerCase(Locale.ENGLISH).replace('_', ' '));
        }
        String demoDesc = demo.toString().trim();
        String subject = demoDesc.isEmpty() ? patientName : patientName + " (" + demoDesc + ")";

        if (!pastVisits.isEmpty()) {
            long completedCount = pastVisits.stream()
                    .filter(v -> AppointmentStatus.COMPLETED.name().equalsIgnoreCase(v.status()))
                    .count();
            PastVisitDto latest = pastVisits.get(0);
            String latestDate = latest.visitedAt() != null ? latest.visitedAt().format(SHORT_DATE_FMT) : "an earlier date";
            String complaintText = (latest.chiefComplaint() != null && !latest.chiefComplaint().isBlank())
                    ? latest.chiefComplaint()
                    : "follow-up care";
            sentences.add(String.format(
                    "%s has %d recorded prior visit(s) (%d completed), most recently on %s with %s (%s) for %s.",
                    subject, pastVisits.size(), completedCount, latestDate,
                    latest.doctorName(), latest.specialty(), complaintText));

            Set<String> meds = new LinkedHashSet<>();
            for (int i = 0; i < Math.min(3, pastVisits.size()); i++) {
                meds.addAll(pastVisits.get(i).prescribedMedications());
            }
            if (!meds.isEmpty()) {
                List<String> medList = meds.stream().limit(5).toList();
                sentences.add("Previously prescribed medications include " + String.join(", ", medList) + ".");
                highlights.add("Recent medications: " + String.join(", ", medList));
            }
        } else {
            sentences.add(subject + " has no prior visits recorded on PulseCare.");
            highlights.add("First recorded visit on platform (no prior visit history).");
        }

        if (!questionnaires.isEmpty()) {
            QuestionnaireResponseDto latestQ = questionnaires.get(0);
            List<String> flags = new ArrayList<>();
            if (latestQ.fever()) flags.add("fever");
            if (latestQ.chestPain()) flags.add("chest pain");
            if (latestQ.shortnessOfBreath()) flags.add("shortness of breath");

            String flagSentence = flags.isEmpty() ? "" : " Flagged symptoms: " + String.join(", ", flags) + ".";
            sentences.add(String.format(
                    "Across %d pre-visit questionnaire(s), the latest intake reports '%s' lasting %d day(s) with pain %d/10 (triage urgency: %s).%s",
                    questionnaires.size(),
                    latestQ.chiefComplaint() != null ? latestQ.chiefComplaint() : "symptoms",
                    latestQ.durationDays(),
                    latestQ.painLevel(),
                    latestQ.urgency(),
                    flagSentence));

            highlights.add(String.format(
                    "Latest questionnaire: %s — %dd, pain %d/10 (%s)",
                    latestQ.chiefComplaint() != null ? latestQ.chiefComplaint() : "N/A",
                    latestQ.durationDays(),
                    latestQ.painLevel(),
                    latestQ.urgency()));
            if (!flags.isEmpty()) {
                highlights.add("Reported warning symptoms: " + String.join(", ", flags));
            }
        }

        if (allergies != null && !allergies.isBlank()) {
            sentences.add("Known allergies: " + allergies.trim() + ".");
            highlights.add("Allergies: " + allergies.trim());
        }
        if (conditions != null && !conditions.isBlank()) {
            sentences.add("Reported chronic conditions: " + conditions.trim() + ".");
            highlights.add("Conditions: " + conditions.trim());
        }

        return new AiSummaryResult(
                String.join(" ", sentences),
                highlights.stream().limit(5).toList(),
                false,
                ADVISORY_DISCLAIMER
        );
    }

    private record AiSummaryResult(
            String plainLanguageSummary,
            List<String> keyHighlights,
            boolean aiPowered,
            String disclaimer
    ) {}

    private record AiPastVisitPayload(
            String date,
            String doctor_name,
            String specialty,
            String consultation_type,
            String status,
            String chief_complaint,
            String notes,
            String summary_advice,
            List<String> prescribed_medications
    ) {}

    private record AiQuestionnairePayload(
            String date,
            String chief_complaint,
            List<String> symptoms,
            int duration_days,
            int pain_level,
            boolean fever,
            boolean chest_pain,
            boolean shortness_of_breath,
            String urgency,
            String rationale
    ) {}

    private record AiHistoryRequestPayload(
            String patient_name,
            Integer patient_age,
            String patient_gender,
            String blood_group,
            String allergies,
            String conditions,
            String current_complaint,
            List<AiPastVisitPayload> past_visits,
            List<AiQuestionnairePayload> questionnaires
    ) {}

    private record AiHistoryResponsePayload(
            String plain_language_summary,
            List<String> key_highlights,
            Boolean ai_powered,
            String disclaimer
    ) {}
}


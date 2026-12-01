package com.group6.healthcare.clinic.dto;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;

/**
 * Pre-visit AI plain-language brief of a patient's historical visits, prescriptions,
 * health profile, and triage questionnaires presented to the clinician (FR-07 / FR-15).
 */
public record PatientHistorySummaryResponse(
        UUID appointmentId,
        UUID patientId,
        String patientName,
        Integer age,
        String gender,
        String bloodGroup,
        String allergies,
        String conditions,
        String plainLanguageSummary,
        List<String> keyHighlights,
        boolean aiPowered,
        String disclaimer,
        List<PastVisitDto> pastVisits,
        List<QuestionnaireResponseDto> questionnaires
) {
    public record PastVisitDto(
            UUID appointmentId,
            OffsetDateTime visitedAt,
            String doctorName,
            String specialty,
            String consultationType,
            String status,
            String chiefComplaint,
            String notes,
            String summaryAdvice,
            List<String> prescribedMedications
    ) {}

    public record QuestionnaireResponseDto(
            UUID assessmentId,
            OffsetDateTime submittedAt,
            String chiefComplaint,
            List<String> symptoms,
            int durationDays,
            int painLevel,
            boolean fever,
            boolean chestPain,
            boolean shortnessOfBreath,
            String urgency,
            String rationale
    ) {}
}


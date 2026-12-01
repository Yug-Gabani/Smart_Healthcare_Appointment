package com.group6.healthcare.clinic;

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
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.user.dto.DataExportResponse;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.group6.healthcare.user.service.ComplianceService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
@ActiveProfiles("test")
class ConsultationServiceTest {

    @Autowired ConsultationService consultationService;
    @Autowired ConsultationSessionRepository sessionRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;
    @Autowired ComplianceService complianceService;

    private User patient;
    private User doctorUser;
    private Doctor doctor;
    private DoctorSlot slot;
    private Appointment videoAppointment;

    @BeforeEach
    void setUp() {
        sessionRepository.deleteAll();
        appointmentRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        patient = userRepository.save(User.builder()
                .email("telepatient@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Tele Patient")
                .role(Role.PATIENT)
                .enabled(true)
                .build());

        doctorUser = userRepository.save(User.builder()
                .email("teledoctor@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Dr. Tele Clinician")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());

        doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Dr. Tele Clinician")
                .specialty("General Medicine")
                .hospital("PulseCare Virtual Clinic")
                .rating(new BigDecimal("4.9"))
                .build());

        slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusMinutes(10))
                .booked(true)
                .build());

        videoAppointment = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CONFIRMED)
                .chiefComplaint("Migraine and visual auras")
                .build());
    }

    @Test
    @DisplayName("Authorized patient or doctor can get or initialize a video consultation room")
    void testGetOrCreateSessionAuthorized() {
        ConsultationSessionResponse response = consultationService.getOrCreateSession(
                videoAppointment.getId(),
                patient.getId()
        );

        assertThat(response).isNotNull();
        assertThat(response.appointmentId()).isEqualTo(videoAppointment.getId());
        assertThat(response.roomId()).isNotBlank();
        assertThat(response.status()).isEqualTo(ConsultationSessionStatus.SCHEDULED);
        assertThat(response.patientName()).isEqualTo("Tele Patient");
        assertThat(response.doctorName()).contains("Dr. Tele Clinician");
    }

    @Test
    @DisplayName("Unauthorized third-party user cannot access consultation session")
    void testUnauthorizedAccessRejected() {
        UUID strangerId = UUID.randomUUID();

        assertThatThrownBy(() -> consultationService.getOrCreateSession(videoAppointment.getId(), strangerId))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("not an authorized participant");
    }

    @Test
    @DisplayName("In-person appointment rejects video consultation initialization")
    void testInPersonAppointmentRejected() {
        Appointment clinicAppt = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .consultationType(ConsultationType.IN_PERSON)
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CONFIRMED)
                .chiefComplaint("Physical checkup")
                .build());

        assertThatThrownBy(() -> consultationService.getOrCreateSession(clinicAppt.getId(), patient.getId()))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("in-person clinic visit");
    }

    @Test
    @DisplayName("Clinician or patient can push and poll WebRTC signaling messages")
    void testWebRtcSignalingMessageBus() {
        // Patient sends WebRTC SDP Offer
        ConsultationSignalMessage offerMsg = new ConsultationSignalMessage(
                "OFFER",
                patient.getId(),
                "PATIENT",
                "{\"type\":\"offer\",\"sdp\":\"v=0...\"}",
                System.currentTimeMillis()
        );
        consultationService.pushSignal(videoAppointment.getId(), offerMsg);

        // Doctor polls for signals from patient
        List<ConsultationSignalMessage> doctorSignals = consultationService.pollSignals(
                videoAppointment.getId(),
                doctorUser.getId(),
                0L
        );

        assertThat(doctorSignals).isNotEmpty();
        assertThat(doctorSignals.get(0).type()).isEqualTo("OFFER");
        assertThat(doctorSignals.get(0).senderId()).isEqualTo(patient.getId());

        // Patient polling must not receive their own message back
        List<ConsultationSignalMessage> patientSignals = consultationService.pollSignals(
                videoAppointment.getId(),
                patient.getId(),
                0L
        );
        assertThat(patientSignals).isEmpty();
    }

    @Test
    @DisplayName("Ending consultation generates structured clinical summary and completes appointment")
    void testEndConsultationAndSummaryGeneration() {
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        ConsultationEndRequest endReq = new ConsultationEndRequest(
                "Live video dialogue: patient reports recurrent headaches.",
                "Prescribed analgesics, rest in dark room, hydration.",
                "Patient alert, BP 120/80, normal neurological responses.",
                "Review digital prescription; maintain symptom log.",
                "Follow up in 10 days if headaches persist."
        );

        ConsultationSessionResponse finished = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                endReq
        );

        assertThat(finished.status()).isEqualTo(ConsultationSessionStatus.COMPLETED);
        assertThat(finished.summaryChiefComplaint()).isEqualTo("Migraine and visual auras");
        assertThat(finished.summaryObservations()).contains("BP 120/80");
        assertThat(finished.summaryDoctorAdvice()).contains("Prescribed analgesics");

        // Verify appointment status was marked COMPLETED in database
        Appointment updatedAppt = appointmentRepository.findById(videoAppointment.getId()).orElseThrow();
        assertThat(updatedAppt.getStatus()).isEqualTo(AppointmentStatus.COMPLETED);
    }

    @Test
    @DisplayName("Unauthorized user cannot push/poll signals, start, or end consultation")
    void testUnauthorizedSignalStartAndEndRejected() {
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());
        UUID strangerId = UUID.randomUUID();

        ConsultationSignalMessage hijackSignal = new ConsultationSignalMessage(
                "CHAT",
                strangerId,
                "PATIENT",
                "unauthorized message",
                System.currentTimeMillis()
        );

        assertThatThrownBy(() -> consultationService.pushSignal(videoAppointment.getId(), hijackSignal))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("not an authorized participant");

        assertThatThrownBy(() -> consultationService.pollSignals(videoAppointment.getId(), strangerId, 0L))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("not an authorized participant");

        assertThatThrownBy(() -> consultationService.startConsultation(videoAppointment.getId(), strangerId))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("not an authorized participant");

        assertThatThrownBy(() -> consultationService.endConsultation(videoAppointment.getId(), strangerId, null))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("not an authorized participant");
    }

    @Test
    @DisplayName("Patient cannot end consultation or spoof END_CALL signal")
    void testPatientCannotEndConsultationOrSpoofEndCall() {
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        assertThatThrownBy(() -> consultationService.endConsultation(videoAppointment.getId(), patient.getId(), null))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("Only the assigned clinician");

        ConsultationSignalMessage spoofedEnd = new ConsultationSignalMessage(
                "END_CALL",
                patient.getId(),
                "PATIENT",
                "spoofed",
                System.currentTimeMillis()
        );
        assertThatThrownBy(() -> consultationService.pushSignal(videoAppointment.getId(), spoofedEnd))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("Unsupported or restricted signal type");
    }

    @Test
    @DisplayName("Cancelled, expired, and no-show appointments reject room access, signaling, and completion")
    void testTerminatedAppointmentsRejected() {
        for (AppointmentStatus blocked : List.of(
                AppointmentStatus.CANCELLED,
                AppointmentStatus.EXPIRED,
                AppointmentStatus.NO_SHOW)) {
            videoAppointment.setStatus(blocked);
            appointmentRepository.save(videoAppointment);

            assertThatThrownBy(() -> consultationService.getOrCreateSession(videoAppointment.getId(), patient.getId()))
                    .isInstanceOf(BusinessRuleException.class)
                    .hasMessageContaining("unavailable");

            assertThatThrownBy(() -> consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId()))
                    .isInstanceOf(BusinessRuleException.class)
                    .hasMessageContaining("unavailable");

            assertThatThrownBy(() -> consultationService.pollSignals(videoAppointment.getId(), patient.getId(), 0L))
                    .isInstanceOf(BusinessRuleException.class)
                    .hasMessageContaining("unavailable");

            ConsultationSignalMessage msg = new ConsultationSignalMessage(
                    "CHAT", patient.getId(), "PATIENT", "hello", System.currentTimeMillis());
            assertThatThrownBy(() -> consultationService.pushSignal(videoAppointment.getId(), msg))
                    .isInstanceOf(BusinessRuleException.class)
                    .hasMessageContaining("unavailable");
        }
    }

    @Test
    @DisplayName("Completed consultation cannot be restarted, signaled, or ended twice, and exports in compliance data")
    void testCompletedSessionLockoutAndComplianceExport() {
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());
        consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest("Patient discussed headaches.", "Hydrate and rest.", null, null, null)
        );

        // Session response is read-only and non-joinable
        ConsultationSessionResponse after = consultationService.getOrCreateSession(videoAppointment.getId(), doctorUser.getId());
        assertThat(after.status()).isEqualTo(ConsultationSessionStatus.COMPLETED);
        assertThat(after.canJoin()).isFalse();

        assertThatThrownBy(() -> consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId()))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("already been completed");

        assertThatThrownBy(() -> consultationService.endConsultation(videoAppointment.getId(), doctorUser.getId(), null))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("already been completed");

        ConsultationSignalMessage msg = new ConsultationSignalMessage(
                "CHAT", patient.getId(), "PATIENT", "late message", System.currentTimeMillis());
        assertThatThrownBy(() -> consultationService.pushSignal(videoAppointment.getId(), msg))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("completed consultation");

        // Patient can still poll once to receive the clinician's END_CALL broadcast
        List<ConsultationSignalMessage> endSignals = consultationService.pollSignals(
                videoAppointment.getId(), patient.getId(), 0L);
        assertThat(endSignals).anyMatch(s -> "END_CALL".equals(s.type()));

        // Compliance GDPR export includes consultation session transcript & summary
        DataExportResponse export = complianceService.exportUserData(patient.getId());
        assertThat(export.consultationSessions()).hasSize(1);
        assertThat(export.consultationSessions().get(0).get("appointmentId")).isEqualTo(videoAppointment.getId());
        assertThat(export.consultationSessions().get(0).get("transcript")).isEqualTo("Patient discussed headaches.");
        assertThat(export.consultationSessions().get(0).get("summaryCommunication")).isNotNull();
        assertThat(export.consultationSessions().get(0).get("summaryDoctorAdvice")).isNotNull();
    }

    @Test
    @DisplayName("Clinician notes, vitals, and audit history are preserved separately from communication summary")
    void testClinicalPrecedenceAuditNotePreservationAndSeparatedSummary() {
        String auditNote = "[OVERRIDE 2026-12-01T10:00Z] High -> Normal urgency confirmed by cardiologist";
        videoAppointment.setNotes(auditNote);
        appointmentRepository.save(videoAppointment);

        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());
        ConsultationSessionResponse completed = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest(
                        "",
                        "Continue aspirin 81mg daily",
                        "BP 134/86 mmHg, Pulse 78 bpm, Temp 98.4 °F",
                        "ECG and fasting lipid panel",
                        "Clinic follow-up in 5 days"
                )
        );

        Appointment reloaded = appointmentRepository.findById(videoAppointment.getId()).orElseThrow();
        assertThat(reloaded.getStatus()).isEqualTo(AppointmentStatus.COMPLETED);
        assertThat(reloaded.getNotes()).isEqualTo(auditNote);

        // No synthetic dialogue fabricated when transcript and chat history are empty
        assertThat(completed.transcript()).isEmpty();
        assertThat(completed.summaryObservations()).isEqualTo("BP 134/86 mmHg, Pulse 78 bpm, Temp 98.4 °F");
        assertThat(completed.summaryDoctorAdvice()).isEqualTo("Continue aspirin 81mg daily");
        assertThat(completed.summaryPrescribedActions()).isEqualTo("ECG and fasting lipid panel");
        assertThat(completed.summaryFollowUp()).isEqualTo("Clinic follow-up in 5 days");
        assertThat(completed.summaryCommunication())
                .isNotBlank()
                .doesNotContain("[OVERRIDE")
                .doesNotContain("Clinical Observations & Telemetry:");
    }

    @Test
    @DisplayName("Durable dialogue preserves repeated messages and reconstructs blank transcripts chronologically")
    void testDurableDialoguePersistenceAndBlankTranscriptReconstruction() {
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        consultationService.pushSignal(videoAppointment.getId(), new ConsultationSignalMessage(
                "TRANSCRIPT_CHUNK",
                patient.getId(),
                "PATIENT",
                "{\"id\":\"t-1\",\"speaker\":\"Tele Patient\",\"text\":\"Yes\",\"time\":\"10:01\"}",
                1000L
        ));
        consultationService.pushSignal(videoAppointment.getId(), new ConsultationSignalMessage(
                "CHAT",
                doctorUser.getId(),
                "DOCTOR",
                "{\"id\":\"c-1\",\"sender\":\"Dr. Tele Clinician\",\"text\":\"Any fever today?\",\"time\":\"10:02\"}",
                2000L
        ));
        consultationService.pushSignal(videoAppointment.getId(), new ConsultationSignalMessage(
                "TRANSCRIPT_CHUNK",
                patient.getId(),
                "PATIENT",
                "{\"id\":\"t-2\",\"speaker\":\"Tele Patient\",\"text\":\"Yes\",\"time\":\"10:03\"}",
                3000L
        ));

        // Polling as doctor returns the 2 peer (patient) signals; durable dialogue keeps all 3 messages from both participants
        List<ConsultationSignalMessage> polled = consultationService.pollSignals(videoAppointment.getId(), doctorUser.getId(), 0L);
        assertThat(polled).hasSize(2);

        List<ConsultationSignalMessage> durable = consultationService.getDialogueHistory(videoAppointment.getId(), patient.getId());
        assertThat(durable).hasSize(3);
        assertThat(durable.get(0).payload()).contains("\"t-1\"");
        assertThat(durable.get(1).payload()).contains("Any fever today?");
        assertThat(durable.get(2).payload()).contains("\"t-2\"");

        ConsultationSessionResponse completed = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest("   ", "Rest and monitor temperature.", "", "", "")
        );

        assertThat(completed.transcript())
                .contains("[10:01] Tele Patient (PATIENT): Yes")
                .contains("] Dr. Tele Clinician (DOCTOR): Any fever today?")
                .contains("[10:03] Tele Patient (PATIENT): Yes");
        // Both repeated "Yes" lines survive
        assertThat(completed.transcript().split("\\[10:0[13]\\] Tele Patient \\(PATIENT\\): Yes", -1)).hasSize(3);
        // No synthetic fake vitals like 120/80 invented when clinician left vitals blank
        assertThat(completed.summaryObservations()).doesNotContain("120/80").doesNotContain("74 bpm");
    }
}

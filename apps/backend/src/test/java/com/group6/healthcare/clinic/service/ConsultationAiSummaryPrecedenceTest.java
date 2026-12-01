package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSessionResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.math.BigDecimal;
import java.time.OffsetDateTime;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.test.web.client.ExpectedCount.once;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.jsonPath;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

@SpringBootTest
@ActiveProfiles("test")
class ConsultationAiSummaryPrecedenceTest {

    @Autowired ConsultationService consultationService;
    @Autowired ConsultationSessionRepository sessionRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;

    private Object originalAiUrl;
    private User patient;
    private User doctorUser;
    private Appointment videoAppointment;

    @BeforeEach
    void setUp() {
        sessionRepository.deleteAll();
        appointmentRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        originalAiUrl = ReflectionTestUtils.getField(consultationService, "aiServiceUrl");

        patient = userRepository.save(User.builder()
                .email("ai-patient@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Avery Patient")
                .role(Role.PATIENT)
                .enabled(true)
                .build());

        doctorUser = userRepository.save(User.builder()
                .email("ai-doctor@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Morgan Clinician")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());

        Doctor doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Morgan Clinician")
                .specialty("Internal Medicine")
                .hospital("PulseCare Clinic")
                .rating(new BigDecimal("4.8"))
                .build());

        DoctorSlot slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusMinutes(10))
                .booked(true)
                .build());

        videoAppointment = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .consultationType(ConsultationType.VIDEO)
                .status(AppointmentStatus.CONFIRMED)
                .urgency(Urgency.URGENT)
                .chiefComplaint("Persistent palpitations")
                .notes("[ACCEPT 2026-12-01T09:30Z] Urgent priority accepted")
                .build());
    }

    @AfterEach
    void tearDown() {
        consultationService.setRestClient(RestClient.builder().build());
        ReflectionTestUtils.setField(consultationService, "aiServiceUrl", originalAiUrl);
    }

    @Test
    @DisplayName("Clinician inputs are forwarded to AI service and take strict precedence over conflicting AI values")
    void clinicianFieldsBeatConflictingAiSummaryResponse() {
        ReflectionTestUtils.setField(consultationService, "aiServiceUrl", "http://ai-mock.local");
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer mockServer = MockRestServiceServer.bindTo(builder).build();

        String aiResponseJson = """
                {
                  "chief_complaint": "Persistent palpitations",
                  "communication_summary": "Clinician reviewed palpitations and ordered ambulatory ECG monitoring.",
                  "observations": "AI_HALLUCINATED_BP_110_70",
                  "doctor_advice": "AI_OVERWRITTEN_ADVICE",
                  "prescribed_actions": "AI_OVERWRITTEN_MEDS",
                  "follow_up": "AI_OVERWRITTEN_FOLLOW_UP",
                  "safety_disclaimer": "Clinician verified"
                }
                """;

        mockServer.expect(once(), requestTo("http://ai-mock.local/summarize-consultation"))
                .andExpect(method(HttpMethod.POST))
                .andExpect(jsonPath("$.patient_name").value("Avery Patient"))
                .andExpect(jsonPath("$.doctor_name").value("Dr. Morgan Clinician"))
                .andExpect(jsonPath("$.chief_complaint").value("Persistent palpitations"))
                .andExpect(jsonPath("$.doctor_notes").value("Avoid caffeine and monitor resting heart rate."))
                .andExpect(jsonPath("$.observations").value("BP 138/88, Pulse 104 bpm"))
                .andExpect(jsonPath("$.prescribed_actions").value("12-lead ECG and thyroid panel"))
                .andExpect(jsonPath("$.follow_up").value("Cardiology review in 72 hours"))
                .andRespond(withSuccess(aiResponseJson, MediaType.APPLICATION_JSON));

        consultationService.setRestClient(builder.build());
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        ConsultationSessionResponse completed = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest(
                        "[10:00] Avery Patient (PATIENT): Heart racing since morning.",
                        "Avoid caffeine and monitor resting heart rate.",
                        "BP 138/88, Pulse 104 bpm",
                        "12-lead ECG and thyroid panel",
                        "Cardiology review in 72 hours"
                )
        );

        mockServer.verify();

        // Strict clinician precedence preserved even when AI returned conflicting strings
        assertThat(completed.summaryCommunication()).isEqualTo("Clinician reviewed palpitations and ordered ambulatory ECG monitoring.");
        assertThat(completed.summaryObservations()).isEqualTo("BP 138/88, Pulse 104 bpm");
        assertThat(completed.summaryDoctorAdvice()).isEqualTo("Avoid caffeine and monitor resting heart rate.");
        assertThat(completed.summaryPrescribedActions()).isEqualTo("12-lead ECG and thyroid panel");
        assertThat(completed.summaryFollowUp()).isEqualTo("Cardiology review in 72 hours");

        // Audit stamp in Appointment.notes remains intact
        Appointment saved = appointmentRepository.findById(videoAppointment.getId()).orElseThrow();
        assertThat(saved.getNotes()).isEqualTo("[ACCEPT 2026-12-01T09:30Z] Urgent priority accepted");
    }

    @Test
    @DisplayName("AI summary fills empty optional clinician fields while keeping communication summary separated")
    void aiSummaryFillsEmptyOptionalClinicianFields() {
        ReflectionTestUtils.setField(consultationService, "aiServiceUrl", "http://ai-mock.local");
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer mockServer = MockRestServiceServer.bindTo(builder).build();

        String aiResponseJson = """
                {
                  "chief_complaint": "Persistent palpitations",
                  "communication_summary": "Patient reported occasional evening palpitations without syncope.",
                  "observations": "Patient reported resting heart rate 96 bpm during episode.",
                  "doctor_advice": "AI fallback advice should not override clinician notes",
                  "prescribed_actions": "Schedule Holter monitor",
                  "follow_up": "Return in 1 week or sooner for chest pain.",
                  "safety_disclaimer": "Clinician verified"
                }
                """;

        mockServer.expect(once(), requestTo("http://ai-mock.local/summarize-consultation"))
                .andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess(aiResponseJson, MediaType.APPLICATION_JSON));

        consultationService.setRestClient(builder.build());
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        ConsultationSessionResponse completed = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest(
                        "[10:00] Avery Patient (PATIENT): Resting heart rate reached 96 bpm.",
                        "Clinician advised hydration log.",
                        "",
                        "",
                        ""
                )
        );

        mockServer.verify();
        assertThat(completed.summaryCommunication()).isEqualTo("Patient reported occasional evening palpitations without syncope.");
        assertThat(completed.summaryObservations()).isEqualTo("Patient reported resting heart rate 96 bpm during episode.");
        assertThat(completed.summaryDoctorAdvice()).isEqualTo("Clinician advised hydration log.");
        assertThat(completed.summaryPrescribedActions()).isEqualTo("Schedule Holter monitor");
        assertThat(completed.summaryFollowUp()).isEqualTo("Return in 1 week or sooner for chest pain.");
    }

    @Test
    @DisplayName("Fallback summary condenses dialogue takeaways and strips filler when AI service is disabled")
    void fallbackSummaryCondensesDialogueAndStripsFiller() {
        ReflectionTestUtils.setField(consultationService, "aiServiceUrl", "");
        consultationService.startConsultation(videoAppointment.getId(), doctorUser.getId());

        String noisyDialogue = String.join("\n",
                "[10:00] Avery Patient (PATIENT): Hello doctor",
                "[10:00] Avery Patient (PATIENT): Can you hear me?",
                "[10:01] Avery Patient (PATIENT): Palpitations started two days ago after coffee.",
                "[10:01] Avery Patient (PATIENT): Palpitations started two days ago after coffee.",
                "[10:02] Dr. Morgan Clinician (DOCTOR): Reduce caffeine and schedule an ECG."
        );

        ConsultationSessionResponse completed = consultationService.endConsultation(
                videoAppointment.getId(),
                doctorUser.getId(),
                new ConsultationEndRequest(noisyDialogue, "Reduce caffeine intake.", "", "", "")
        );

        assertThat(completed.summaryCommunication())
                .contains("Key Takeaways:")
                .contains("Palpitations started two days ago after coffee.")
                .contains("Reduce caffeine and schedule an ECG.")
                .doesNotContain("Can you hear me")
                .doesNotContain("Hello doctor");
    }
}

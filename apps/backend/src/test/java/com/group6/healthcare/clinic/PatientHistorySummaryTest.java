package com.group6.healthcare.clinic;

import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.web.servlet.MockMvc;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.OffsetDateTime;

import static org.hamcrest.Matchers.containsString;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
class PatientHistorySummaryTest {

    @Autowired MockMvc mvc;
    @Autowired JwtService jwtService;
    @Autowired PasswordEncoder passwordEncoder;
    @Autowired UserRepository userRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired TriageAssessmentRepository triageRepository;
    @Autowired ConsultationSessionRepository consultationSessionRepository;
    @Autowired PrescriptionRepository prescriptionRepository;
    @Autowired PrescriptionItemRepository prescriptionItemRepository;

    private String doctorToken;
    private String otherDoctorToken;
    private String patientToken;
    private Appointment upcomingAppointment;

    @BeforeEach
    void setUp() {
        prescriptionItemRepository.deleteAll();
        prescriptionRepository.deleteAll();
        consultationSessionRepository.deleteAll();
        appointmentRepository.deleteAll();
        triageRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        User patient = userRepository.save(User.builder()
                .email("history.patient@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Riya Sharma")
                .role(Role.PATIENT)
                .dateOfBirth(LocalDate.now().minusYears(34))
                .gender("FEMALE")
                .bloodGroup("O+")
                .allergies("Penicillin")
                .conditions("Mild Asthma")
                .enabled(true)
                .build());
        patientToken = jwtService.generateAccessToken(patient);

        User doctorUser = userRepository.save(User.builder()
                .email("history.doc@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Dr. Aarav Mehta")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());
        doctorToken = jwtService.generateAccessToken(doctorUser);

        Doctor doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Dr. Aarav Mehta")
                .specialty("General Medicine")
                .hospital("PulseCare Clinic")
                .consultationFee(new BigDecimal("600.00"))
                .status(DoctorStatus.APPROVED)
                .rating(new BigDecimal("4.9"))
                .build());

        User otherDoctorUser = userRepository.save(User.builder()
                .email("other.doc@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Dr. Other")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());
        otherDoctorToken = jwtService.generateAccessToken(otherDoctorUser);
        doctorRepository.save(Doctor.builder()
                .userId(otherDoctorUser.getId())
                .fullName("Dr. Other")
                .specialty("Dermatology")
                .hospital("Skin Clinic")
                .status(DoctorStatus.APPROVED)
                .rating(new BigDecimal("4.5"))
                .build());

        TriageAssessment pastTriage = triageRepository.save(TriageAssessment.builder()
                .patientId(patient.getId())
                .chiefComplaint("Persistent dry cough")
                .symptomsJson("[\"dry cough\",\"mild fever\"]")
                .durationDays(4)
                .painLevel(5)
                .fever(true)
                .chestPain(false)
                .shortnessOfBreath(false)
                .urgency(Urgency.URGENT)
                .rationale("Fever with persistent cough")
                .suggestedSpecialty("General Medicine")
                .aiPowered(false)
                .build());

        DoctorSlot pastSlot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().minusDays(14))
                .booked(true)
                .build());

        Appointment pastVisit = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(pastSlot.getId())
                .assessmentId(pastTriage.getId())
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.URGENT)
                .status(AppointmentStatus.COMPLETED)
                .chiefComplaint("Persistent dry cough")
                .notes("Chest clear on visual assessment")
                .build());

        consultationSessionRepository.save(ConsultationSession.builder()
                .appointmentId(pastVisit.getId())
                .roomId("pc-room-past-01")
                .status(ConsultationSessionStatus.COMPLETED)
                .summaryDoctorAdvice("Warm fluids and inhaler PRN")
                .build());

        Prescription rx = prescriptionRepository.save(Prescription.builder()
                .appointmentId(pastVisit.getId())
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .status(PrescriptionStatus.SIGNED)
                .signedAt(OffsetDateTime.now().minusDays(14))
                .build());

        prescriptionItemRepository.save(PrescriptionItem.builder()
                .prescriptionId(rx.getId())
                .drugName("Azithromycin")
                .dose("500 mg")
                .frequency("1x daily")
                .duration("3 days")
                .mealTimingCsv("AFTER_BREAKFAST")
                .position(0)
                .build());

        TriageAssessment currentTriage = triageRepository.save(TriageAssessment.builder()
                .patientId(patient.getId())
                .chiefComplaint("Wheezing at night")
                .symptomsJson("[\"wheezing\",\"fatigue\"]")
                .durationDays(2)
                .painLevel(4)
                .fever(false)
                .chestPain(false)
                .shortnessOfBreath(true)
                .urgency(Urgency.URGENT)
                .rationale("Shortness of breath with asthma history")
                .suggestedSpecialty("General Medicine")
                .aiPowered(false)
                .build());

        DoctorSlot upcomingSlot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusHours(2))
                .booked(true)
                .build());

        upcomingAppointment = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(upcomingSlot.getId())
                .assessmentId(currentTriage.getId())
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.URGENT)
                .status(AppointmentStatus.BOOKED)
                .chiefComplaint("Wheezing at night")
                .build());
    }

    @Test
    @DisplayName("FR-07 / FR-15: Doctor receives plain-language history summary, past visits, and questionnaires")
    void doctorGetsPreVisitHistorySummary() throws Exception {
        mvc.perform(get("/api/v1/appointments/{id}/patient-history-summary", upcomingAppointment.getId())
                        .header("Authorization", "Bearer " + doctorToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.data.patientName").value("Riya Sharma"))
                .andExpect(jsonPath("$.data.age").value(34))
                .andExpect(jsonPath("$.data.allergies").value("Penicillin"))
                .andExpect(jsonPath("$.data.conditions").value("Mild Asthma"))
                .andExpect(jsonPath("$.data.plainLanguageSummary", containsString("Riya Sharma")))
                .andExpect(jsonPath("$.data.plainLanguageSummary", containsString("Azithromycin")))
                .andExpect(jsonPath("$.data.plainLanguageSummary", containsString("Penicillin")))
                .andExpect(jsonPath("$.data.keyHighlights").isArray())
                .andExpect(jsonPath("$.data.disclaimer", containsString("never a diagnosis")))
                .andExpect(jsonPath("$.data.pastVisits.length()").value(1))
                .andExpect(jsonPath("$.data.pastVisits[0].prescribedMedications[0]", containsString("Azithromycin")))
                .andExpect(jsonPath("$.data.questionnaires.length()").value(2))
                .andExpect(jsonPath("$.data.questionnaires[0].chiefComplaint").value("Wheezing at night"));
    }

    @Test
    @DisplayName("Patients and unassigned doctors cannot access another doctor's patient history summary")
    void unauthorizedAccessBlocked() throws Exception {
        mvc.perform(get("/api/v1/appointments/{id}/patient-history-summary", upcomingAppointment.getId())
                        .header("Authorization", "Bearer " + patientToken))
                .andExpect(status().isForbidden());

        mvc.perform(get("/api/v1/appointments/{id}/patient-history-summary", upcomingAppointment.getId())
                        .header("Authorization", "Bearer " + otherDoctorToken))
                .andExpect(status().isBadRequest());
    }
}


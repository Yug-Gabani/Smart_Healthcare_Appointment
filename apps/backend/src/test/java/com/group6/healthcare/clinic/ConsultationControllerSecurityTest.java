package com.group6.healthcare.clinic;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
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
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.web.servlet.MockMvc;

import java.math.BigDecimal;
import java.time.OffsetDateTime;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
class ConsultationControllerSecurityTest {

    @Autowired MockMvc mvc;
    @Autowired ObjectMapper om;
    @Autowired JwtService jwtService;
    @Autowired PasswordEncoder passwordEncoder;
    @Autowired UserRepository userRepository;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired ConsultationSessionRepository sessionRepository;
    @Autowired PrescriptionRepository prescriptionRepository;
    @Autowired PrescriptionItemRepository prescriptionItemRepository;

    private String patientToken;
    private String otherPatientToken;
    private String doctorToken;
    private String otherDoctorToken;
    private Appointment videoAppointment;

    @BeforeEach
    void setUp() {
        prescriptionItemRepository.deleteAll();
        prescriptionRepository.deleteAll();
        sessionRepository.deleteAll();
        appointmentRepository.deleteAll();
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        User patient = userRepository.save(User.builder()
                .email("sec.patient@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Assigned Patient")
                .role(Role.PATIENT)
                .enabled(true)
                .build());

        User otherPatient = userRepository.save(User.builder()
                .email("sec.other.patient@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Other Patient")
                .role(Role.PATIENT)
                .enabled(true)
                .build());

        User doctorUser = userRepository.save(User.builder()
                .email("sec.doctor@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Dr. Assigned Clinician")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());

        User otherDoctorUser = userRepository.save(User.builder()
                .email("sec.other.doctor@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345!"))
                .fullName("Dr. Other Clinician")
                .role(Role.DOCTOR)
                .enabled(true)
                .build());

        Doctor doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Dr. Assigned Clinician")
                .specialty("General Medicine")
                .hospital("PulseCare Clinic")
                .rating(new BigDecimal("4.9"))
                .build());

        doctorRepository.save(Doctor.builder()
                .userId(otherDoctorUser.getId())
                .fullName("Dr. Other Clinician")
                .specialty("Dermatology")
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
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CONFIRMED)
                .chiefComplaint("Persistent headache")
                .build());

        patientToken = jwtService.generateAccessToken(patient);
        otherPatientToken = jwtService.generateAccessToken(otherPatient);
        doctorToken = jwtService.generateAccessToken(doctorUser);
        otherDoctorToken = jwtService.generateAccessToken(otherDoctorUser);
    }

    @Test
    @DisplayName("Unauthenticated requests to consultation endpoints return 401")
    void unauthenticatedRequestsRejected() throws Exception {
        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId()))
                .andExpect(status().isUnauthorized());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signals"))
                .andExpect(status().isUnauthorized());
    }

    @Test
    @DisplayName("Patients and unrelated doctors cannot hijack signaling or end consultations")
    void idorAndRoleEnforcementOnConsultationEndpoints() throws Exception {
        // Assigned doctor initializes and starts the session
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/start")
                        .header("Authorization", "Bearer " + doctorToken))
                .andExpect(status().isOk());

        ConsultationSignalMessage chatSignal = new ConsultationSignalMessage(
                "CHAT", null, null, "{\"text\":\"hello\"}", 0L);

        // Unrelated patient & unrelated doctor cannot push or poll signals
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signal")
                        .header("Authorization", "Bearer " + otherPatientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(chatSignal)))
                .andExpect(status().isBadRequest());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signals")
                        .header("Authorization", "Bearer " + otherDoctorToken))
                .andExpect(status().isBadRequest());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/dialogue"))
                .andExpect(status().isUnauthorized());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/dialogue")
                        .header("Authorization", "Bearer " + otherPatientToken))
                .andExpect(status().isBadRequest());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/dialogue")
                        .header("Authorization", "Bearer " + otherDoctorToken))
                .andExpect(status().isBadRequest());

        // Assigned patient can signal CHAT and TRANSCRIPT_CHUNK (including repeated "Yes"), but cannot spoof END_CALL
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signal")
                        .header("Authorization", "Bearer " + patientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(chatSignal)))
                .andExpect(status().isOk());

        ConsultationSignalMessage speechYes1 = new ConsultationSignalMessage(
                "TRANSCRIPT_CHUNK", null, null, "{\"id\":\"s1\",\"text\":\"Yes\",\"speaker\":\"Patient One\",\"time\":\"10:01\"}", 0L);
        ConsultationSignalMessage speechYes2 = new ConsultationSignalMessage(
                "TRANSCRIPT_CHUNK", null, null, "{\"id\":\"s2\",\"text\":\"Yes\",\"speaker\":\"Patient One\",\"time\":\"10:01\"}", 0L);
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signal")
                        .header("Authorization", "Bearer " + patientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(speechYes1)))
                .andExpect(status().isOk());
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signal")
                        .header("Authorization", "Bearer " + patientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(speechYes2)))
                .andExpect(status().isOk());

        mvc.perform(get("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/dialogue")
                        .header("Authorization", "Bearer " + doctorToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.data.length()").value(3))
                .andExpect(jsonPath("$.data[1].type").value("TRANSCRIPT_CHUNK"))
                .andExpect(jsonPath("$.data[2].payload").value("{\"id\":\"s2\",\"text\":\"Yes\",\"speaker\":\"Patient One\",\"time\":\"10:01\"}"));

        ConsultationSignalMessage endCallSpoof = new ConsultationSignalMessage(
                "END_CALL", null, null, "spoof", 0L);
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/signal")
                        .header("Authorization", "Bearer " + patientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(endCallSpoof)))
                .andExpect(status().isBadRequest());

        // Assigned patient gets 403 Forbidden when attempting to conclude the consultation
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/end")
                        .header("Authorization", "Bearer " + patientToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(new ConsultationEndRequest("hi", "fake notes", null, null, null))))
                .andExpect(status().isForbidden());

        // Unrelated doctor gets 400 when attempting to conclude another doctor's consultation
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/end")
                        .header("Authorization", "Bearer " + otherDoctorToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(new ConsultationEndRequest("hi", "hijack", null, null, null))))
                .andExpect(status().isBadRequest());

        // Assigned doctor concludes the consultation cleanly
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/end")
                        .header("Authorization", "Bearer " + doctorToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(new ConsultationEndRequest("Patient reported headache.", "Rest and hydrate.", null, null, null))))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.data.status").value("COMPLETED"));

        // Duplicate /end on already-completed session fails cleanly with 400
        mvc.perform(post("/api/v1/consultations/appointments/" + videoAppointment.getId() + "/end")
                        .header("Authorization", "Bearer " + doctorToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(om.writeValueAsString(new ConsultationEndRequest("Overwrite", "Overwrite", null, null, null))))
                .andExpect(status().isBadRequest());

        // Compliance GDPR export endpoint includes consultationSessions
        mvc.perform(get("/api/v1/compliance/export")
                        .header("Authorization", "Bearer " + patientToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.consultationSessions[0].appointmentId").value(videoAppointment.getId().toString()))
                .andExpect(jsonPath("$.consultationSessions[0].transcript").value("Patient reported headache."))
                .andExpect(jsonPath("$.consultationSessions[0].summaryCommunication").isNotEmpty());
    }

    @Test
    @DisplayName("Cancelled and in-person appointments are rejected at HTTP consultation endpoints")
    void cancelledAndInPersonAppointmentsRejectedAtHttpLayer() throws Exception {
        Appointment inPersonAppt = appointmentRepository.save(Appointment.builder()
                .patientId(videoAppointment.getPatientId())
                .doctorId(videoAppointment.getDoctorId())
                .slotId(videoAppointment.getSlotId())
                .consultationType(ConsultationType.IN_PERSON)
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CONFIRMED)
                .chiefComplaint("Clinic checkup")
                .build());

        Appointment cancelledAppt = appointmentRepository.save(Appointment.builder()
                .patientId(videoAppointment.getPatientId())
                .doctorId(videoAppointment.getDoctorId())
                .slotId(videoAppointment.getSlotId())
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CANCELLED)
                .chiefComplaint("Cancelled telehealth")
                .build());

        for (Appointment blocked : new Appointment[]{inPersonAppt, cancelledAppt}) {
            mvc.perform(get("/api/v1/consultations/appointments/" + blocked.getId())
                            .header("Authorization", "Bearer " + doctorToken))
                    .andExpect(status().isBadRequest());

            mvc.perform(post("/api/v1/consultations/appointments/" + blocked.getId() + "/start")
                            .header("Authorization", "Bearer " + doctorToken))
                    .andExpect(status().isBadRequest());

            mvc.perform(post("/api/v1/consultations/appointments/" + blocked.getId() + "/end")
                            .header("Authorization", "Bearer " + doctorToken)
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(om.writeValueAsString(new ConsultationEndRequest("hi", "notes", null, null, null))))
                    .andExpect(status().isBadRequest());
        }
    }
}


package com.group6.healthcare.user.service;

import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorReview;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorReviewRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.dto.DataExportResponse;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;

import java.time.LocalDate;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class ComplianceServiceTest {

    @Test
    void exportUserDataAndDeleteAccountScrubsPiiAndCancelsUpcoming() {
        UserRepository userRepo = mock(UserRepository.class);
        RefreshTokenRepository refreshRepo = mock(RefreshTokenRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        ConsultationSessionRepository sessionRepo = mock(ConsultationSessionRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorRepository doctorRepo = mock(DoctorRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        TriageAttachmentRepository attachRepo = mock(TriageAttachmentRepository.class);
        DoctorReviewRepository reviewRepo = mock(DoctorReviewRepository.class);

        ComplianceService service = new ComplianceService(
                userRepo, refreshRepo, apptRepo, sessionRepo, slotRepo,
                doctorRepo, rxRepo, triageRepo, attachRepo, reviewRepo);

        UUID userId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        User user = User.builder()
                .id(userId).email("p@example.com").fullName("Rohan").phone("+919876543210")
                .role(Role.PATIENT).dateOfBirth(LocalDate.of(1998, 5, 1)).enabled(true).build();
        Appointment appt = Appointment.builder()
                .id(apptId).patientId(userId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.BOOKED).consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.URGENT).chiefComplaint("Fever").build();
        Doctor doc = Doctor.builder().id(docId).fullName("Dr. Shah").specialty("Medicine").hospital("City").build();
        ConsultationSession session = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1")
                .status(ConsultationSessionStatus.COMPLETED).transcript("hi").build();
        Prescription rx = Prescription.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).status(PrescriptionStatus.SIGNED).notes("rx").build();
        TriageAssessment triage = TriageAssessment.builder()
                .id(UUID.randomUUID()).chiefComplaint("Fever").urgency(Urgency.URGENT).symptomsJson("[]").build();
        TriageAttachment att = TriageAttachment.builder()
                .id(UUID.randomUUID()).fileName("lab.pdf").fileCategory("BLOOD_REPORT").build();
        DoctorReview rev = DoctorReview.builder()
                .id(UUID.randomUUID()).doctorId(docId).rating(5).comment("Great").build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).booked(true).build();

        when(userRepo.findById(userId)).thenReturn(Optional.of(user));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(userId)).thenReturn(List.of(appt));
        when(doctorRepo.findAllById(any())).thenReturn(List.of(doc));
        when(sessionRepo.findByAppointmentIdIn(List.of(apptId))).thenReturn(List.of(session));
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(userId)).thenReturn(List.of(rx));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(userId)).thenReturn(List.of(triage));
        when(attachRepo.findByPatientIdOrderByCreatedAtDesc(userId)).thenReturn(List.of(att));
        when(reviewRepo.findByPatientIdOrderByCreatedAtDesc(userId)).thenReturn(List.of(rev));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));

        DataExportResponse export = service.exportUserData(userId);
        assertThat(export.appointments()).hasSize(1);
        assertThat(export.consultationSessions()).hasSize(1);
        assertThat(export.prescriptions()).hasSize(1);
        assertThat(export.triageAssessments()).hasSize(1);
        assertThat(export.medicalAttachments()).hasSize(1);
        assertThat(export.reviews()).hasSize(1);

        service.deleteAccount(userId);
        assertThat(appt.getStatus()).isEqualTo(AppointmentStatus.CANCELLED);
        assertThat(slot.isBooked()).isFalse();
        assertThat(user.isDeleted()).isTrue();
        assertThat(user.isEnabled()).isFalse();
        assertThat(user.getEmail()).startsWith("deleted_");
        verify(refreshRepo).revokeAllForUser(userId);

        UUID missing = UUID.randomUUID();
        when(userRepo.findById(missing)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.exportUserData(missing)).isInstanceOf(ResourceNotFoundException.class);
        assertThatThrownBy(() -> service.deleteAccount(missing)).isInstanceOf(ResourceNotFoundException.class);
    }
}

package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.DoctorMeResponse;
import com.group6.healthcare.clinic.dto.UpdateDoctorProfileRequest;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.TriageAttachmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.core.io.Resource;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.access.AccessDeniedException;

import java.math.BigDecimal;
import java.nio.file.Files;
import java.nio.file.Path;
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

class DoctorProfileAndFileStorageTest {

    @Test
    void doctorProfileUpdateResubmitAndListLeaves() {
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorScheduleTemplateRepository tmplRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        DoctorLeaveRepository leaveRepo = mock(DoctorLeaveRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        SlotGeneratorService slotGen = mock(SlotGeneratorService.class);
        UserRepository userRepo = mock(UserRepository.class);

        DoctorProfileService svc = new DoctorProfileService(
                docRepo, tmplRepo, slotRepo, leaveRepo, slotGen);
        org.springframework.test.util.ReflectionTestUtils.setField(svc, "appointmentRepository", apptRepo);

        UUID userId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        Doctor approved = Doctor.builder()
                .id(docId).userId(userId).fullName("Dr. A").specialty("Med").status(DoctorStatus.APPROVED).build();

        when(docRepo.findByUserId(userId)).thenReturn(Optional.of(approved));
        when(docRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(tmplRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(docId)).thenReturn(List.of());
        when(leaveRepo.findByDoctorIdOrderByStartDateAsc(docId))
                .thenReturn(List.of(DoctorLeave.builder()
                        .id(UUID.randomUUID()).doctorId(docId).startDate(LocalDate.now().plusDays(1))
                        .endDate(LocalDate.now().plusDays(2)).reason("Trip").build()));

        DoctorMeResponse updated = svc.updateMyProfile(userId, new UpdateDoctorProfileRequest(
                "Dr. B", "Cardio", "Pulse", UUID.randomUUID(), "MCI-1", 10, BigDecimal.valueOf(800),
                "EN,HI", "Bio", "https://img"));
        assertThat(updated.fullName()).isEqualTo("Dr. B");
        assertThat(svc.listLeaves(userId)).hasSize(1);

        // Cannot resubmit APPROVED
        assertThatThrownBy(() -> svc.resubmitForReview(userId)).isInstanceOf(BusinessRuleException.class);

        // Pending cannot update
        approved.setStatus(DoctorStatus.PENDING);
        assertThatThrownBy(() -> svc.updateMyProfile(userId, new UpdateDoctorProfileRequest(
                null, null, null, null, null, null, null, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        // Rejected can resubmit
        approved.setStatus(DoctorStatus.REJECTED);
        DoctorMeResponse resubmitted = svc.resubmitForReview(userId);
        assertThat(resubmitted.status()).isEqualTo(DoctorStatus.PENDING);

        when(docRepo.findByUserId(userId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> svc.getMyProfile(userId)).isInstanceOf(ResourceNotFoundException.class);
    }

    @Test
    void fileStorageServiceCoversLoadResourceLinksAndGuards(@TempDir Path tempDir) throws Exception {
        TriageAttachmentRepository repo = mock(TriageAttachmentRepository.class);
        FileStorageService svc = new FileStorageService(
                tempDir.toString(), "pulsecare", repo, Optional.empty());

        UUID patientId = UUID.randomUUID();
        UUID assessId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        when(repo.save(any())).thenAnswer(inv -> {
            TriageAttachment a = inv.getArgument(0);
            if (a.getId() == null) a.setId(UUID.randomUUID());
            return a;
        });

        MockMultipartFile file = new MockMultipartFile("file", "report.pdf", "application/pdf", "%PDF-1.4".getBytes());
        var resp = svc.storeFile(patientId, file, "MRI", assessId, apptId);
        assertThat(resp.fileCategory()).isEqualTo("MRI");

        // Load existing stored file
        String storedName = resp.fileUrl().substring(resp.fileUrl().lastIndexOf('/') + 1);
        Resource res = svc.loadAsResource(storedName);
        assertThat(res.exists()).isTrue();

        assertThatThrownBy(() -> svc.loadAsResource("../secret.txt")).isInstanceOf(IllegalArgumentException.class);
        assertThatThrownBy(() -> svc.loadAsResource("missing.pdf")).isInstanceOf(ResourceNotFoundException.class);

        TriageAttachment att = TriageAttachment.builder()
                .id(resp.id()).patientId(patientId).storedFileName(storedName).fileUrl(resp.fileUrl()).build();
        when(repo.findByAssessmentId(assessId)).thenReturn(List.of(att));
        assertThat(svc.getAttachmentsForAssessment(assessId)).hasSize(1);

        when(repo.findByIdIn(List.of(resp.id()))).thenReturn(List.of(att));
        svc.linkAttachmentsToAppointment(null, apptId);
        svc.linkAttachmentsToAppointment(List.of(), apptId);
        svc.linkAttachmentsToAppointment(List.of(resp.id()), apptId);
        assertThat(att.getAppointmentId()).isEqualTo(apptId);

        when(repo.findById(resp.id())).thenReturn(Optional.of(att));
        assertThatThrownBy(() -> svc.deleteAttachment(UUID.randomUUID(), resp.id(), false))
                .isInstanceOf(AccessDeniedException.class);
        svc.deleteAttachment(patientId, resp.id(), false);
        assertThat(Files.exists(tempDir.resolve(storedName))).isFalse();
        verify(repo).delete(att);
    }
}

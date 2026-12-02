package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.dto.DoctorMeResponse;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.DoctorProfileService;
import com.group6.healthcare.clinic.service.SlotGeneratorService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.contains;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class DoctorSuspendReapplyTest {

    @Mock private DoctorRepository doctorRepository;
    @Mock private DoctorScheduleTemplateRepository templateRepository;
    @Mock private DoctorSlotRepository slotRepository;
    @Mock private DoctorLeaveRepository leaveRepository;
    @Mock private SlotGeneratorService slotGenerator;
    @Mock private UserRepository userRepository;
    @Mock private UserNotificationService notificationService;

    private DoctorProfileService service;

    @BeforeEach
    void setUp() {
        service = new DoctorProfileService(
                doctorRepository, templateRepository, slotRepository, leaveRepository, slotGenerator);
        ReflectionTestUtils.setField(service, "userRepository", userRepository);
        ReflectionTestUtils.setField(service, "notificationService", notificationService);
    }

    @Test
    @DisplayName("Suspended doctor can re-apply, transitions to PENDING, and notifies all admins")
    void suspendedDoctorCanReapplyAndNotifiesAdmins() {
        UUID userId = UUID.randomUUID();
        UUID doctorId = UUID.randomUUID();
        UUID adminId = UUID.randomUUID();

        Doctor suspended = Doctor.builder()
                .id(doctorId)
                .userId(userId)
                .fullName("Doctor1")
                .specialty("Cardiology")
                .status(DoctorStatus.SUSPENDED)
                .rejectionReason("The licence expired")
                .reviewedAt(OffsetDateTime.now().minusDays(1))
                .reviewedBy(adminId)
                .build();

        User admin = User.builder().id(adminId).email("admin@pulsecare.com").fullName("Admin").role(Role.ADMIN).build();

        when(doctorRepository.findByUserId(userId)).thenReturn(Optional.of(suspended));
        when(templateRepository.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doctorId)).thenReturn(List.of());
        when(userRepository.findByRole(Role.ADMIN)).thenReturn(List.of(admin));

        DoctorMeResponse response = service.resubmitForReview(userId);

        assertThat(response.status()).isEqualTo(DoctorStatus.PENDING);
        assertThat(suspended.getStatus()).isEqualTo(DoctorStatus.PENDING);
        assertThat(suspended.getRejectionReason()).isNull();
        assertThat(suspended.getReviewedAt()).isNull();
        assertThat(suspended.getReviewedBy()).isNull();
        verify(doctorRepository).save(suspended);
        verify(notificationService).notify(
                eq(adminId),
                eq(NotificationType.SYSTEM),
                eq("Suspended doctor re-applied"),
                contains("Doctor1"),
                eq("/admin#doctors"),
                eq(doctorId.toString())
        );
    }

    @Test
    @DisplayName("Approved doctor cannot resubmit profile")
    void approvedDoctorCannotResubmit() {
        UUID userId = UUID.randomUUID();
        Doctor approved = Doctor.builder()
                .id(UUID.randomUUID())
                .userId(userId)
                .fullName("Doctor2")
                .status(DoctorStatus.APPROVED)
                .build();

        when(doctorRepository.findByUserId(userId)).thenReturn(Optional.of(approved));

        assertThatThrownBy(() -> service.resubmitForReview(userId))
                .isInstanceOf(BusinessRuleException.class);
        verify(doctorRepository, never()).save(any());
        verify(notificationService, never()).notify(any(), any(), any(), any(), any(), any());
    }
}

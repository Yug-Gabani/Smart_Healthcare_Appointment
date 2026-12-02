package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.DoctorMeResponse;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.time.LocalTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class AdminDoctorServiceTest {

    private DoctorRepository doctorRepo;
    private DoctorScheduleTemplateRepository templateRepo;
    private UserRepository userRepo;
    private AppointmentRepository apptRepo;
    private AdminDoctorService service;

    private UUID doctorId;
    private UUID adminId;
    private UUID docUserId;

    @BeforeEach
    void setUp() {
        doctorRepo = mock(DoctorRepository.class);
        templateRepo = mock(DoctorScheduleTemplateRepository.class);
        userRepo = mock(UserRepository.class);
        apptRepo = mock(AppointmentRepository.class);
        service = new AdminDoctorService(doctorRepo, templateRepo, userRepo, apptRepo);

        doctorId = UUID.randomUUID();
        adminId = UUID.randomUUID();
        docUserId = UUID.randomUUID();

        when(doctorRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void listApproveRejectSuspendReinstateAndGuardTransitions() {
        Doctor pending = Doctor.builder()
                .id(doctorId).userId(docUserId).fullName("Dr. Patel").specialty("Cardiology")
                .status(DoctorStatus.PENDING).reviewCount(null).build();
        DoctorScheduleTemplate tmpl = DoctorScheduleTemplate.builder()
                .id(UUID.randomUUID()).doctorId(doctorId).dayOfWeek(1)
                .startTime(LocalTime.of(9, 0)).endTime(LocalTime.of(12, 0)).slotDurationMinutes(30).build();
        User user = User.builder().id(docUserId).email("patel@clinic.com").phone("+919876543210").build();

        when(doctorRepo.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(pending));
        when(doctorRepo.findByStatus(DoctorStatus.PENDING)).thenReturn(List.of(pending));
        when(templateRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(doctorId)).thenReturn(List.of(tmpl));
        when(userRepo.findById(docUserId)).thenReturn(Optional.of(user));
        when(apptRepo.countByDoctorId(doctorId)).thenReturn(10L);
        when(apptRepo.countByDoctorIdAndStatus(any(), any())).thenReturn(6L);

        List<DoctorMeResponse> all = service.listByStatus(null);
        assertThat(all).hasSize(1);
        assertThat(all.get(0).email()).isEqualTo("patel@clinic.com");
        assertThat(all.get(0).totalAppointments()).isEqualTo(10L);
        assertThat(service.listByStatus(DoctorStatus.PENDING)).hasSize(1);

        when(doctorRepo.findById(doctorId)).thenReturn(Optional.of(pending));
        assertThat(service.approve(doctorId, adminId).status()).isEqualTo(DoctorStatus.APPROVED);
        assertThatThrownBy(() -> service.approve(doctorId, adminId)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> service.reinstate(doctorId, adminId)).isInstanceOf(BusinessRuleException.class);

        assertThat(service.suspend(doctorId, adminId, "Audit review").status()).isEqualTo(DoctorStatus.SUSPENDED);
        assertThatThrownBy(() -> service.suspend(doctorId, adminId, "Again")).isInstanceOf(BusinessRuleException.class);

        assertThat(service.reinstate(doctorId, adminId).status()).isEqualTo(DoctorStatus.APPROVED);

        assertThat(service.reject(doctorId, adminId, "Invalid reg").status()).isEqualTo(DoctorStatus.REJECTED);
        assertThatThrownBy(() -> service.reject(doctorId, adminId, "Again")).isInstanceOf(BusinessRuleException.class);

        UUID missing = UUID.randomUUID();
        when(doctorRepo.findById(missing)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.approve(missing, adminId)).isInstanceOf(ResourceNotFoundException.class);
    }
}


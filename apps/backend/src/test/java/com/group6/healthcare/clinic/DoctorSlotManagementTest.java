package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorLeaveRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.DoctorProfileService;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

/**
 * Doctor-side slot management regressions:
 *   - duplicate ad-hoc slot returns a clean 409 instead of a DB 500
 *   - ad-hoc slot on a leave day is rejected
 *   - leave that covers an already-booked appointment is rejected
 *   - overlapping leaves are rejected
 *   - past start date for a leave is rejected
 *   - deleting a slot doesn't blow up when no Redis hold exists
 */
@SpringBootTest
@ActiveProfiles("test")
class DoctorSlotManagementTest {

    @Autowired DoctorProfileService doctorProfileService;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired DoctorLeaveRepository leaveRepository;
    @Autowired DoctorScheduleTemplateRepository templateRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;

    private User doctorUser;
    private User patient;
    private Doctor doctor;

    @BeforeEach
    void seed() {
        appointmentRepository.deleteAll();
        slotRepository.deleteAll();
        leaveRepository.deleteAll();
        templateRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        patient = userRepository.save(User.builder()
                .email("dsm.pat." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("DSM Patient").role(Role.PATIENT).enabled(true).build());
        doctorUser = userRepository.save(User.builder()
                .email("dsm.doc." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("DSM Doc").role(Role.DOCTOR).enabled(true).build());
        doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Dr. Slot Management")
                .specialty("Orthopedics")
                .hospital("Test Clinic")
                .status(DoctorStatus.APPROVED)
                .consultationFee(new BigDecimal("500"))
                .rating(new BigDecimal("4.4"))
                .build());
    }

    @Test
    void duplicateAdHocSlotReturnsConflict() {
        OffsetDateTime when = OffsetDateTime.now().plusDays(2).withHour(10).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot first = doctorProfileService.addAdHocSlot(doctorUser.getId(), when);
        assertThat(first.getId()).isNotNull();

        assertThatThrownBy(() -> doctorProfileService.addAdHocSlot(doctorUser.getId(), when))
                .isInstanceOf(ConflictException.class)
                .hasMessageContaining("already exists");
    }

    @Test
    void addAdHocSlotRejectedOnLeaveDate() {
        LocalDate tomorrow = LocalDate.now().plusDays(1);
        doctorProfileService.createLeave(doctorUser.getId(),
                new CreateDoctorLeaveRequest(tomorrow, tomorrow, "Personal"));

        OffsetDateTime slotOnLeaveDay = tomorrow.atTime(10, 0).atOffset(OffsetDateTime.now().getOffset());
        assertThatThrownBy(() -> doctorProfileService.addAdHocSlot(doctorUser.getId(), slotOnLeaveDay))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("leave");
    }

    @Test
    void leaveOverBookedAppointmentIsRejected() {
        OffsetDateTime slotTime = OffsetDateTime.now().plusDays(3).withHour(14).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId()).slotAt(slotTime).booked(true).build());
        // Seed a live appointment directly so the test doesn't need the full booking flow.
        appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId()).doctorId(doctor.getId()).slotId(slot.getId())
                .consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.BOOKED).build());

        LocalDate leaveDay = slotTime.toLocalDate();
        assertThatThrownBy(() -> doctorProfileService.createLeave(doctorUser.getId(),
                new CreateDoctorLeaveRequest(leaveDay, leaveDay, "Oops")))
                .isInstanceOf(ConflictException.class)
                .hasMessageContaining("appointment");

        // The appointment and the slot must still exist, untouched.
        assertThat(appointmentRepository.findAll()).hasSize(1);
        assertThat(slotRepository.findById(slot.getId())).isPresent();
    }

    @Test
    void overlappingLeaveIsRejected() {
        LocalDate start = LocalDate.now().plusDays(5);
        LocalDate end = start.plusDays(3);
        doctorProfileService.createLeave(doctorUser.getId(),
                new CreateDoctorLeaveRequest(start, end, "First trip"));

        assertThatThrownBy(() -> doctorProfileService.createLeave(doctorUser.getId(),
                new CreateDoctorLeaveRequest(start.plusDays(2), end.plusDays(5), "Second trip")))
                .isInstanceOf(ConflictException.class)
                .hasMessageContaining("overlaps");
    }

    @Test
    void leaveStartInPastIsRejected() {
        LocalDate yesterday = LocalDate.now().minusDays(1);
        LocalDate tomorrow = LocalDate.now().plusDays(1);
        assertThatThrownBy(() -> doctorProfileService.createLeave(doctorUser.getId(),
                new CreateDoctorLeaveRequest(yesterday, tomorrow, "Back-dated")))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("past");
    }

    @Test
    void deleteUnbookedSlotSucceedsAndIsIdempotentOnMissingRedisHold() {
        OffsetDateTime when = OffsetDateTime.now().plusDays(1).withHour(11).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot s = doctorProfileService.addAdHocSlot(doctorUser.getId(), when);

        doctorProfileService.deleteSlot(doctorUser.getId(), s.getId());
        assertThat(slotRepository.findById(s.getId())).isEmpty();
    }

    @Test
    void deleteBookedSlotIsRejected() {
        OffsetDateTime when = OffsetDateTime.now().plusDays(1).withHour(11).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot s = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId()).slotAt(when).booked(true).build());

        assertThatThrownBy(() -> doctorProfileService.deleteSlot(doctorUser.getId(), s.getId()))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("booked");
    }

    @Test
    void deleteAnotherDoctorsSlotIsRejected() {
        User otherDoctorUser = userRepository.save(User.builder()
                .email("dsm.other." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("Other Doc").role(Role.DOCTOR).enabled(true).build());
        Doctor other = doctorRepository.save(Doctor.builder()
                .userId(otherDoctorUser.getId()).fullName("Dr. Other")
                .specialty("ENT").hospital("Test Clinic")
                .status(DoctorStatus.APPROVED).rating(new BigDecimal("4.0")).build());

        OffsetDateTime when = OffsetDateTime.now().plusDays(1);
        DoctorSlot othersSlot = slotRepository.save(DoctorSlot.builder()
                .doctorId(other.getId()).slotAt(when).booked(false).build());

        assertThatThrownBy(() -> doctorProfileService.deleteSlot(doctorUser.getId(), othersSlot.getId()))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("another doctor");
    }

    @Test
    void deleteMissingSlotIs404() {
        assertThatThrownBy(() -> doctorProfileService.deleteSlot(doctorUser.getId(), UUID.randomUUID()))
                .isInstanceOf(ResourceNotFoundException.class);
    }
}

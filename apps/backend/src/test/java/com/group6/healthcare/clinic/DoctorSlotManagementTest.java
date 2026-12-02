package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.CreateDoctorLeaveRequest;
import com.group6.healthcare.clinic.dto.ReplaceScheduleRequest;
import com.group6.healthcare.clinic.dto.ScheduleTemplateDto;
import com.group6.healthcare.clinic.service.AppointmentService;
import com.group6.healthcare.clinic.service.DoctorService;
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
import java.time.LocalTime;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.util.List;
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
    @Autowired DoctorService doctorService;
    @Autowired AppointmentService appointmentService;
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

    @Test
    void listOpenSlotsPreservesDoctorManualEditsAndClinicTimezone() {
        // Schedule only 1 hour/week (2 slots/week = ~8 slots over 30 days, < 24 threshold)
        LocalDate nextTuesday = LocalDate.now().plusDays(1);
        while (nextTuesday.getDayOfWeek().getValue() != 2) {
            nextTuesday = nextTuesday.plusDays(1);
        }
        doctorProfileService.replaceSchedule(doctorUser.getId(), new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 2, LocalTime.of(10, 0), LocalTime.of(11, 0), 30)
        )));

        // Verify generated slots are in Asia/Kolkata (+05:30)
        var initialSlots = doctorService.listOpenSlots(doctor.getId());
        assertThat(initialSlots).isNotEmpty();
        ZoneId ist = ZoneId.of("Asia/Kolkata");
        assertThat(initialSlots.get(0).slotAt().atZoneSameInstant(ist).toLocalTime())
                .isEqualTo(LocalTime.of(10, 0));

        // Doctor deletes the first slot and adds one ad-hoc slot at 16:00 IST
        UUID deletedId = initialSlots.get(0).id();
        doctorProfileService.deleteSlot(doctorUser.getId(), deletedId);

        OffsetDateTime adHocIst = nextTuesday.atTime(16, 0).atZone(ist).toOffsetDateTime();
        DoctorSlot adHoc = doctorProfileService.addAdHocSlot(doctorUser.getId(), adHocIst);

        // Patient-facing listOpenSlots and getDoctor must NOT wipe the ad-hoc slot or revive the deleted one
        var afterEdits = doctorService.listOpenSlots(doctor.getId());
        assertThat(afterEdits).noneMatch(s -> s.id().equals(deletedId));
        assertThat(afterEdits).anyMatch(s -> s.id().equals(adHoc.getId()));

        var docSummary = doctorService.getDoctor(doctor.getId());
        assertThat(docSummary.openSlotCount()).isEqualTo(afterEdits.size());
    }

    @Test
    void shrinkingScheduleToMonTueWedHidesThuFriEvenWithExistingAppointments() {
        // Doctor starts on a Mon-Fri schedule.
        doctorProfileService.replaceSchedule(doctorUser.getId(), new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 1, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 2, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 3, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 4, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 5, LocalTime.of(9, 0), LocalTime.of(11, 0), 30)
        )));

        ZoneId ist = ZoneId.of("Asia/Kolkata");
        var initialSlots = doctorService.listOpenSlots(doctor.getId());
        var thuSlot = initialSlots.stream()
                .filter(s -> s.slotAt().atZoneSameInstant(ist).getDayOfWeek().getValue() == 4)
                .findFirst().orElseThrow();
        var friSlot = initialSlots.stream()
                .filter(s -> s.slotAt().atZoneSameInstant(ist).getDayOfWeek().getValue() == 5)
                .findFirst().orElseThrow();

        // One active booking on Thursday + one cancelled booking on Friday (slot.isBooked remains false per V32).
        var thuAppt = appointmentService.book(patient.getId(),
                new BookAppointmentRequest(doctor.getId(), thuSlot.id(), null, ConsultationType.VIDEO, null, null));
        var friAppt = appointmentService.book(patient.getId(),
                new BookAppointmentRequest(doctor.getId(), friSlot.id(), null, ConsultationType.VIDEO, null, null));
        appointmentService.cancel(patient.getId(), friAppt.id());

        // Doctor restricts weekly schedule to Mon, Tue, Wed only.
        doctorProfileService.replaceSchedule(doctorUser.getId(), new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 1, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 2, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 3, LocalTime.of(9, 0), LocalTime.of(11, 0), 30)
        )));

        var updatedSlots = doctorService.listOpenSlots(doctor.getId());
        assertThat(updatedSlots).isNotEmpty();
        assertThat(updatedSlots)
                .extracting(s -> s.slotAt().atZoneSameInstant(ist).getDayOfWeek().getValue())
                .allMatch(dow -> dow == 1 || dow == 2 || dow == 3);
        assertThat(updatedSlots).noneMatch(s -> s.id().equals(thuSlot.id()) || s.id().equals(friSlot.id()));

        // Existing appointment records stay intact despite slot deactivation.
        assertThat(appointmentRepository.findById(thuAppt.id())).isPresent();
        assertThat(appointmentRepository.findById(friAppt.id())).isPresent();

        // Re-adding Friday reactivates the Friday slot cleanly without unique constraint collision.
        doctorProfileService.replaceSchedule(doctorUser.getId(), new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 1, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 2, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 3, LocalTime.of(9, 0), LocalTime.of(11, 0), 30),
                new ScheduleTemplateDto(null, 5, LocalTime.of(9, 0), LocalTime.of(11, 0), 30)
        )));
        var withFridayBack = doctorService.listOpenSlots(doctor.getId());
        assertThat(withFridayBack).anyMatch(s -> s.id().equals(friSlot.id()));
    }

    @Test
    void highDensityScheduleReturnsFullHorizonBeyond120Slots() {
        // 12 hours/day * 2 slots/hour = 24 slots/day across Mon-Wed (~312 slots over 30 days)
        doctorProfileService.replaceSchedule(doctorUser.getId(), new ReplaceScheduleRequest(List.of(
                new ScheduleTemplateDto(null, 1, LocalTime.of(0, 0), LocalTime.of(12, 0), 30),
                new ScheduleTemplateDto(null, 2, LocalTime.of(0, 0), LocalTime.of(12, 0), 30),
                new ScheduleTemplateDto(null, 3, LocalTime.of(0, 0), LocalTime.of(12, 0), 30)
        )));

        var slots = doctorService.listOpenSlots(doctor.getId());
        assertThat(slots.size()).isGreaterThan(120);

        ZoneId ist = ZoneId.of("Asia/Kolkata");
        assertThat(slots)
                .extracting(s -> s.slotAt().atZoneSameInstant(ist).getDayOfWeek().getValue())
                .allMatch(dow -> dow == 1 || dow == 2 || dow == 3);

        var docSummary = doctorService.getDoctor(doctor.getId());
        assertThat(docSummary.openSlotCount()).isEqualTo(slots.size());
    }

    @Test
    void deleteSlotSoftDeactivatesWhenCancelledAppointmentExistsAndRejectsLiveBooking() {
        OffsetDateTime t1 = OffsetDateTime.now().plusDays(2).withHour(10).withMinute(0).withSecond(0).withNano(0);
        OffsetDateTime t2 = OffsetDateTime.now().plusDays(2).withHour(11).withMinute(0).withSecond(0).withNano(0);
        DoctorSlot bookedSlot = doctorProfileService.addAdHocSlot(doctorUser.getId(), t1);
        DoctorSlot cancelledSlot = doctorProfileService.addAdHocSlot(doctorUser.getId(), t2);

        appointmentService.book(patient.getId(),
                new BookAppointmentRequest(doctor.getId(), bookedSlot.getId(), null, ConsultationType.VIDEO, null, null));
        var cancelledAppt = appointmentService.book(patient.getId(),
                new BookAppointmentRequest(doctor.getId(), cancelledSlot.getId(), null, ConsultationType.VIDEO, null, null));
        appointmentService.cancel(patient.getId(), cancelledAppt.id());

        // Live appointment on window-booked slot (slot.isBooked == false) must still block deletion.
        assertThatThrownBy(() -> doctorProfileService.deleteSlot(doctorUser.getId(), bookedSlot.getId()))
                .isInstanceOf(BusinessRuleException.class)
                .hasMessageContaining("booked");

        // Slot referenced only by a cancelled appointment is soft-deactivated instead of throwing FK error.
        doctorProfileService.deleteSlot(doctorUser.getId(), cancelledSlot.getId());
        var openSlots = doctorService.listOpenSlots(doctor.getId());
        assertThat(openSlots).noneMatch(s -> s.id().equals(cancelledSlot.getId()));
        assertThat(slotRepository.findById(cancelledSlot.getId())).isPresent();
    }
}

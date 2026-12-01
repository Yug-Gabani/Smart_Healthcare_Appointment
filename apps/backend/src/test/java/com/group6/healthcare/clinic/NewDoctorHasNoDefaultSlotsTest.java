package com.group6.healthcare.clinic;

import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.DoctorService;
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
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;

/**
 * Regression: a newly-registered doctor must NOT appear with default slots.
 * The old DoctorService fell back to a hardcoded weekday 09:30/10:30/11:30/
 * 14:00/15:30/17:00 grid whenever the doctor had no weekly template, which
 * meant anyone who signed up was immediately bookable on hours they never
 * agreed to. Fix: without a template, zero slots.
 */
@SpringBootTest
@ActiveProfiles("test")
class NewDoctorHasNoDefaultSlotsTest {

    @Autowired DoctorService doctorService;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;

    private Doctor doctor;

    @BeforeEach
    void seed() {
        slotRepository.deleteAll();
        doctorRepository.deleteAll();
        userRepository.deleteAll();

        User doctorUser = userRepository.save(User.builder()
                .email("nds.doc." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("Secret12345"))
                .fullName("New Doc").role(Role.DOCTOR).enabled(true).build());
        doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName("Dr. Fresh Signup")
                .specialty("Pediatrics")
                .hospital("Test Clinic")
                .status(DoctorStatus.APPROVED)
                .rating(new BigDecimal("4.8"))
                .reviewCount(0)
                .build());
    }

    @Test
    void listOpenSlotsReturnsEmptyWhenNoTemplate() {
        var slots = doctorService.listOpenSlots(doctor.getId());
        assertThat(slots).isEmpty();
    }

    @Test
    void getDoctorReturnsZeroSlotsWhenNoTemplate() {
        var resp = doctorService.getDoctor(doctor.getId());
        assertThat(resp.openSlotCount()).isZero();
        assertThat(resp.nextSlots()).isEmpty();
    }

    @Test
    void replenishIsANoOpWhenNoTemplate() {
        doctorService.replenishForwardSlots(doctor, 30);
        assertThat(slotRepository.findAll()).isEmpty();
    }
}

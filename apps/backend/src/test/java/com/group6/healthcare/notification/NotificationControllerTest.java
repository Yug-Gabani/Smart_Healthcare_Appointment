package com.group6.healthcare.notification;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.DoctorStatus;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.notification.controller.NotificationController;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
@ActiveProfiles("test")
@Transactional
class NotificationControllerTest {

    @Autowired NotificationController notificationController;
    @Autowired UserNotificationService notificationService;
    @Autowired ConsultationService consultationService;
    @Autowired DoctorRepository doctorRepository;
    @Autowired DoctorSlotRepository slotRepository;
    @Autowired AppointmentRepository appointmentRepository;
    @Autowired UserRepository userRepository;
    @Autowired PasswordEncoder passwordEncoder;

    private User patient;
    private User otherPatient;
    private User doctorUser;
    private Appointment appointment;

    @BeforeEach
    void setUp() {
        patient = userRepository.save(User.builder()
                .email("notif-patient-" + UUID.randomUUID() + "@example.com")
                .passwordHash(passwordEncoder.encode("secret"))
                .fullName("Alice Patient")
                .role(Role.PATIENT)
                .build());

        otherPatient = userRepository.save(User.builder()
                .email("notif-other-" + UUID.randomUUID() + "@example.com")
                .passwordHash(passwordEncoder.encode("secret"))
                .fullName("Bob Other")
                .role(Role.PATIENT)
                .build());

        doctorUser = userRepository.save(User.builder()
                .email("notif-doc-" + UUID.randomUUID() + "@example.com")
                .passwordHash(passwordEncoder.encode("secret"))
                .fullName("Jane Doe")
                .role(Role.DOCTOR)
                .build());

        Doctor doctor = doctorRepository.save(Doctor.builder()
                .userId(doctorUser.getId())
                .fullName(doctorUser.getFullName())
                .specialty("Cardiology")
                .hospital("PulseCare Central")
                .status(DoctorStatus.APPROVED)
                .consultationFee(BigDecimal.valueOf(600))
                .rating(BigDecimal.valueOf(4.9))
                .build());

        DoctorSlot slot = slotRepository.save(DoctorSlot.builder()
                .doctorId(doctor.getId())
                .slotAt(OffsetDateTime.now().plusMinutes(10))
                .booked(true)
                .build());

        appointment = appointmentRepository.save(Appointment.builder()
                .patientId(patient.getId())
                .doctorId(doctor.getId())
                .slotId(slot.getId())
                .status(AppointmentStatus.BOOKED)
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE)
                .build());
    }

    @AfterEach
    void tearDown() {
        SecurityContextHolder.clearContext();
    }

    private AppUserPrincipal setAuth(User user) {
        AppUserPrincipal principal = AppUserPrincipal.of(user);
        SecurityContextHolder.getContext().setAuthentication(
                new UsernamePasswordAuthenticationToken(principal, null, principal.getAuthorities())
        );
        return principal;
    }

    @Test
    void doctorStartingConsultationCreatesCallInvitationForPatient() {
        consultationService.startConsultation(appointment.getId(), doctorUser.getId());

        AppUserPrincipal patientPrincipal = setAuth(patient);
        var feed = notificationController.list(patientPrincipal).data();

        assertThat(feed.unreadCount()).isEqualTo(1);
        assertThat(feed.notifications()).hasSize(1);
        var notif = feed.notifications().get(0);
        assertThat(notif.type()).isEqualTo(NotificationType.CALL_INVITATION);
        assertThat(notif.actionUrl()).isEqualTo("/consultation/" + appointment.getId());
        assertThat(notif.read()).isFalse();
    }

    @Test
    void patientCanMarkSingleAndAllNotificationsAsRead() {
        var n1 = notificationService.notify(
                patient.getId(), NotificationType.PHARMACY_DISPATCH,
                "Order ready", "Ready for pickup", "/prescriptions", "ord-1");
        var n2 = notificationService.notify(
                patient.getId(), NotificationType.APPOINTMENT_REMINDER,
                "Upcoming visit", "Starts in 10 mins", "/appointments", "appt-1");

        AppUserPrincipal patientPrincipal = setAuth(patient);
        assertThat(notificationController.list(patientPrincipal).data().unreadCount()).isEqualTo(2);

        var marked = notificationController.markRead(patientPrincipal, n1.id()).data();
        assertThat(marked.read()).isTrue();
        assertThat(notificationController.list(patientPrincipal).data().unreadCount()).isEqualTo(1);

        notificationController.markAllRead(patientPrincipal);
        assertThat(notificationController.list(patientPrincipal).data().unreadCount()).isEqualTo(0);
        assertThat(n2.id()).isNotNull();
    }

    @Test
    void userCannotMarkAnotherUsersNotificationAsRead() {
        var n1 = notificationService.notify(
                patient.getId(), NotificationType.CALL_INVITATION,
                "Call active", "Join now", "/consultation/123", "123");

        AppUserPrincipal otherPrincipal = setAuth(otherPatient);
        assertThatThrownBy(() -> notificationController.markRead(otherPrincipal, n1.id()))
                .isInstanceOf(AccessDeniedException.class);
    }
}

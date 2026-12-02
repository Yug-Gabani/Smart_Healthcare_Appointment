package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.CreateReviewRequest;
import com.group6.healthcare.clinic.dto.DoctorReviewResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorReview;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorReviewRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class DoctorReviewServiceTest {

    private DoctorReviewRepository reviewRepo;
    private AppointmentRepository apptRepo;
    private DoctorRepository doctorRepo;
    private UserRepository userRepo;
    private DoctorReviewService service;

    private UUID patientId;
    private UUID doctorId;
    private UUID apptId;

    @BeforeEach
    void setUp() {
        reviewRepo = mock(DoctorReviewRepository.class);
        apptRepo = mock(AppointmentRepository.class);
        doctorRepo = mock(DoctorRepository.class);
        userRepo = mock(UserRepository.class);
        service = new DoctorReviewService(reviewRepo, apptRepo, doctorRepo, userRepo);

        patientId = UUID.randomUUID();
        doctorId = UUID.randomUUID();
        apptId = UUID.randomUUID();

        when(reviewRepo.save(any())).thenAnswer(inv -> {
            DoctorReview r = inv.getArgument(0);
            if (r.getId() == null) r.setId(UUID.randomUUID());
            return r;
        });
        when(doctorRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void createNamedAndAnonymousReviewsAndQueryEndpoints() {
        Appointment completed = Appointment.builder()
                .id(apptId).patientId(patientId).doctorId(doctorId).status(AppointmentStatus.COMPLETED).build();
        Doctor doc = Doctor.builder()
                .id(doctorId).fullName("Dr. Shah").specialty("Cardiology")
                .rating(BigDecimal.valueOf(4.0)).reviewCount(1).build();

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(completed));
        when(reviewRepo.existsByAppointmentId(apptId)).thenReturn(false);
        when(doctorRepo.findById(doctorId)).thenReturn(Optional.of(doc));
        when(userRepo.findById(patientId)).thenReturn(Optional.of(User.builder().id(patientId).fullName("Aarav").build()));

        DoctorReviewResponse named = service.createReview(patientId, apptId, new CreateReviewRequest(5, "Great!", "Clear", false));
        assertThat(named.patientName()).isEqualTo("Aarav");
        assertThat(doc.getReviewCount()).isEqualTo(2);
        assertThat(doc.getRating()).isEqualByComparingTo("4.50");

        DoctorReviewResponse anon = service.createReview(patientId, apptId, new CreateReviewRequest(4, "Good", "Fast", true));
        assertThat(anon.patientName()).isEqualTo("Verified Patient");

        DoctorReview stored = DoctorReview.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).doctorId(doctorId)
                .patientId(patientId).patientName("Aarav").rating(5).isAnonymous(false).build();
        when(reviewRepo.findByDoctorIdOrderByCreatedAtDesc(doctorId)).thenReturn(List.of(stored));
        assertThat(service.getReviewsForDoctor(doctorId)).hasSize(1);

        when(reviewRepo.findFeaturedReviews(any())).thenReturn(List.of());
        assertThat(service.getFeaturedReviewsForLanding(5)).isEmpty();

        when(reviewRepo.findFeaturedReviews(any())).thenReturn(List.of(stored));
        when(doctorRepo.findAllById(any())).thenReturn(List.of(doc));
        assertThat(service.getFeaturedReviewsForLanding(5)).hasSize(1);

        when(reviewRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(stored));
        assertThat(service.getReviewForAppointment(apptId)).isNotNull();
        when(reviewRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        assertThat(service.getReviewForAppointment(apptId)).isNull();
    }

    @Test
    void validationGuardsThrowExpectedExceptions() {
        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.createReview(patientId, apptId, new CreateReviewRequest(5, null, null, false)))
                .isInstanceOf(ResourceNotFoundException.class);

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(
                Appointment.builder().id(apptId).patientId(UUID.randomUUID()).status(AppointmentStatus.COMPLETED).build()));
        assertThatThrownBy(() -> service.createReview(patientId, apptId, new CreateReviewRequest(5, null, null, false)))
                .isInstanceOf(BusinessRuleException.class);

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(
                Appointment.builder().id(apptId).patientId(patientId).status(AppointmentStatus.BOOKED).build()));
        assertThatThrownBy(() -> service.createReview(patientId, apptId, new CreateReviewRequest(5, null, null, false)))
                .isInstanceOf(BusinessRuleException.class);

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(
                Appointment.builder().id(apptId).patientId(patientId).doctorId(doctorId).status(AppointmentStatus.COMPLETED).build()));
        when(reviewRepo.existsByAppointmentId(apptId)).thenReturn(true);
        assertThatThrownBy(() -> service.createReview(patientId, apptId, new CreateReviewRequest(5, null, null, false)))
                .isInstanceOf(BusinessRuleException.class);

        when(reviewRepo.existsByAppointmentId(apptId)).thenReturn(false);
        when(doctorRepo.findById(doctorId)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> service.createReview(patientId, apptId, new CreateReviewRequest(5, null, null, false)))
                .isInstanceOf(ResourceNotFoundException.class);
    }
}


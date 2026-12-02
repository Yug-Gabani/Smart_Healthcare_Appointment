package com.group6.healthcare.auth.service;

import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.common.exception.RateLimitExceededException;
import com.group6.healthcare.common.exception.GlobalExceptionHandler;
import com.group6.healthcare.user.controller.PatientProfileController;
import com.group6.healthcare.user.dto.PatientProfileResponse;
import com.group6.healthcare.user.dto.UpdatePatientProfileRequest;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import jakarta.servlet.http.HttpServletRequest;
import org.junit.jupiter.api.Test;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.web.multipart.MaxUploadSizeExceededException;

import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.Optional;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class PasswordResetAndProfileControllerTest {

    @Test
    void passwordResetServiceCoversDisabledUsersAndTokenEdgeCases() {
        UserRepository userRepo = mock(UserRepository.class);
        PasswordResetTokenRepository tokenRepo = mock(PasswordResetTokenRepository.class);
        RefreshTokenRepository refreshRepo = mock(RefreshTokenRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        AuthEmailService emailSvc = mock(AuthEmailService.class);

        PasswordResetService svc = new PasswordResetService(userRepo, tokenRepo, refreshRepo, encoder, emailSvc);
        ReflectionTestUtils.setField(svc, "validityMinutes", 60);

        User disabled = User.builder().id(UUID.randomUUID()).email("off@example.com").enabled(false).build();
        when(userRepo.findByEmailIgnoreCase("off@example.com")).thenReturn(Optional.of(disabled));
        svc.requestReset("off@example.com");

        User active = User.builder().id(UUID.randomUUID()).email("on@example.com").enabled(true).isDeleted(false).build();
        when(userRepo.findByEmailIgnoreCase("on@example.com")).thenReturn(Optional.of(active));
        svc.requestReset("on@example.com");
        verify(tokenRepo).invalidateActiveTokensForUser(any(), any());
        verify(emailSvc).sendPasswordResetEmail(any(), any(), any(Integer.class));

        when(tokenRepo.findByTokenHash(any())).thenReturn(Optional.of(
                PasswordResetToken.builder().userId(active.getId()).expiresAt(OffsetDateTime.now().plusHours(1)).build()));
        when(userRepo.findById(active.getId())).thenReturn(Optional.empty());
        assertThatThrownBy(() -> svc.confirmReset("raw", "Pass@123")).isInstanceOf(BusinessRuleException.class);

        when(userRepo.findById(active.getId())).thenReturn(Optional.of(disabled));
        assertThatThrownBy(() -> svc.confirmReset("raw", "Pass@123")).isInstanceOf(BusinessRuleException.class);
    }

    @Test
    void patientProfileControllerGetAndUpdateAllFields() {
        UserRepository userRepo = mock(UserRepository.class);
        PatientProfileController ctrl = new PatientProfileController(userRepo);

        UUID id = UUID.randomUUID();
        AppUserPrincipal p = mock(AppUserPrincipal.class);
        when(p.getId()).thenReturn(id);
        User user = User.builder().id(id).email("pat@example.com").fullName("Pat").build();

        when(userRepo.findById(id)).thenReturn(Optional.of(user));
        when(userRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));

        assertThat(ctrl.get(p).data().email()).isEqualTo("pat@example.com");

        PatientProfileResponse updated = ctrl.update(p, new UpdatePatientProfileRequest(
                "Pat New", "+919876543210", LocalDate.of(1999, 1, 1), "MALE",
                "12 Main", "Ahmedabad", "Gujarat", "380001", "Mom", "+919876543211",
                "O+", "Peanuts", "None")).data();
        assertThat(updated.fullName()).isEqualTo("Pat New");
        assertThat(updated.bloodGroup()).isEqualTo("O+");

        PatientProfileResponse cleared = ctrl.update(p, new UpdatePatientProfileRequest(
                null, "  ", null, " ", " ", " ", " ", " ", " ", " ", " ", " ", " ")).data();
        assertThat(cleared.phone()).isNull();
        assertThat(cleared.bloodGroup()).isNull();

        when(userRepo.findById(id)).thenReturn(Optional.empty());
        assertThatThrownBy(() -> ctrl.get(p)).isInstanceOf(ResourceNotFoundException.class);
    }

    @Test
    void globalExceptionHandlerCoversRemainingStatusHandlers() {
        GlobalExceptionHandler handler = new GlobalExceptionHandler();
        HttpServletRequest req = new MockHttpServletRequest("GET", "/api/test");

        assertThat(handler.handleConflict(new ConflictException("dup"), req).getStatusCode().value()).isEqualTo(409);
        var rlResp = handler.handleRateLimit(new RateLimitExceededException("slow down", 30), req);
        assertThat(rlResp.getStatusCode().value()).isEqualTo(429);
        assertThat(rlResp.getHeaders().getFirst("Retry-After")).isEqualTo("30");
        assertThat(handler.handleInvalidJwt(new JwtService.InvalidTokenException("bad jwt", null), req).getStatusCode().value()).isEqualTo(401);
        assertThat(handler.handleForbidden(new AccessDeniedException("no"), req).getStatusCode().value()).isEqualTo(403);
        assertThat(handler.handleUploadTooLarge(new MaxUploadSizeExceededException(10 * 1024 * 1024), req).getStatusCode().value()).isEqualTo(413);
        assertThat(handler.handleUploadTooLarge(new MaxUploadSizeExceededException(-1), req).getStatusCode().value()).isEqualTo(413);
        assertThat(handler.handleUnexpected(new RuntimeException("boom"), req).getStatusCode().value()).isEqualTo(500);
    }
}

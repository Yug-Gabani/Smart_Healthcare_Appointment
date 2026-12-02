package com.group6.healthcare.auth;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.service.AuthEmailService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.SpyBean;
import org.springframework.http.MediaType;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.web.servlet.MockMvc;
import org.mockito.ArgumentCaptor;

import java.util.Map;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.ArgumentMatchers.argThat;
import static org.mockito.Mockito.verify;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
class PasswordResetOtpAndInstantTest {

    @Autowired MockMvc mvc;
    @Autowired ObjectMapper objectMapper;
    @Autowired UserRepository userRepository;
    @Autowired PasswordResetTokenRepository tokenRepository;
    @Autowired PasswordEncoder passwordEncoder;

    @SpyBean AuthEmailService authEmailService;

    private User user;

    @BeforeEach
    void setup() {
        tokenRepository.deleteAll();
        user = userRepository.save(User.builder()
                .email("otp.user." + UUID.randomUUID() + "@test.local")
                .passwordHash(passwordEncoder.encode("OldPass@123"))
                .fullName("OTP Test User")
                .role(Role.PATIENT)
                .enabled(true)
                .build());
    }

    @Test
    void otpFlowVerifiesAndResetsPassword() throws Exception {
        mvc.perform(post("/api/auth/password-reset/otp-request")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of("email", user.getEmail()))))
                .andExpect(status().isOk());

        ArgumentCaptor<String> otpCaptor = ArgumentCaptor.forClass(String.class);
        verify(authEmailService).sendPasswordResetOtpEmail(
                argThat(u -> u.getId().equals(user.getId())), otpCaptor.capture(), anyInt());
        String otp = otpCaptor.getValue();
        assertThat(otp).matches("^\\d{6}$");

        // OTP is stored in cache/Redis with TTL, not in the SQL password_reset_tokens table
        assertThat(tokenRepository.count()).isZero();

        // Wrong OTP is rejected
        mvc.perform(post("/api/auth/password-reset/verify-otp")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of("email", user.getEmail(), "otp", "000000".equals(otp) ? "111111" : "000000"))))
                .andExpect(status().isBadRequest());

        // Correct OTP passes verification
        mvc.perform(post("/api/auth/password-reset/verify-otp")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of("email", user.getEmail(), "otp", otp))))
                .andExpect(status().isOk());

        // Confirm password reset with OTP
        mvc.perform(post("/api/auth/password-reset/confirm-otp")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "email", user.getEmail(),
                                "otp", otp,
                                "newPassword", "NewStrong@456"))))
                .andExpect(status().isOk());

        // Login works with new password
        mvc.perform(post("/api/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "email", user.getEmail(),
                                "password", "NewStrong@456"))))
                .andExpect(status().isOk());

        // Reusing same OTP is rejected
        mvc.perform(post("/api/auth/password-reset/verify-otp")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of("email", user.getEmail(), "otp", otp))))
                .andExpect(status().isBadRequest());
    }

    @Test
    void instantResetUpdatesPasswordImmediately() throws Exception {
        mvc.perform(post("/api/auth/password-reset/instant")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "email", user.getEmail(),
                                "newPassword", "Instant@789"))))
                .andExpect(status().isOk());

        mvc.perform(post("/api/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "email", user.getEmail(),
                                "password", "Instant@789"))))
                .andExpect(status().isOk());
    }
}

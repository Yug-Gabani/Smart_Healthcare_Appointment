package com.group6.healthcare.auth;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.auth.dto.LoginRequest;
import com.group6.healthcare.auth.dto.RegisterRequest;
import com.group6.healthcare.auth.dto.RequestPasswordResetRequest;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.web.servlet.MockMvc;

import static org.hamcrest.Matchers.containsStringIgnoringCase;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.header;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
class AuthRateLimitIntegrationTest {

    @Autowired MockMvc mvc;
    @Autowired ObjectMapper om;
    @Autowired RefreshTokenRepository refreshTokenRepository;
    @Autowired UserRepository userRepository;
    @Autowired AuthRateLimitService authRateLimitService;

    @BeforeEach
    void setUp() {
        authRateLimitService.clearAll();
        refreshTokenRepository.deleteAll();
        userRepository.deleteAll();
    }

    private String json(Object body) throws Exception {
        return om.writeValueAsString(body);
    }

    private void registerUser(String email, String password) throws Exception {
        var req = new RegisterRequest(
                email, password, "Test User", "+10000000000", Role.PATIENT,
                null, null, null, null);
        mvc.perform(post("/api/auth/register")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(req)))
                .andExpect(status().isCreated());
    }

    @Test
    @DisplayName("Login locks account with 429 Too Many Requests after 5 failed attempts")
    void loginLocksOutAfterFiveFailedAttemptsAndReturns429WithRetryAfter() throws Exception {
        registerUser("victim@example.com", "Secret12345!");

        for (int i = 0; i < 5; i++) {
            mvc.perform(post("/api/auth/login")
                            .header("X-Forwarded-For", "198.51.100.10")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new LoginRequest("victim@example.com", "WrongPass1!" + i))))
                    .andExpect(status().isUnauthorized());
        }

        // 6th attempt must be rejected with 429 even if the correct password is supplied
        mvc.perform(post("/api/auth/login")
                        .header("X-Forwarded-For", "198.51.100.10")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new LoginRequest("VICTIM@example.com", "Secret12345!"))))
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"))
                .andExpect(jsonPath("$.status").value(429))
                .andExpect(jsonPath("$.message", containsStringIgnoringCase("too many failed login attempts")));
    }

    @Test
    @DisplayName("Successful login clears previous failed attempt counter")
    void successfulLoginResetsFailureCounter() throws Exception {
        registerUser("resetuser@example.com", "Secret12345!");

        // 4 failures (below lockout threshold of 5)
        for (int i = 0; i < 4; i++) {
            mvc.perform(post("/api/auth/login")
                            .header("X-Forwarded-For", "198.51.100.11")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new LoginRequest("resetuser@example.com", "WrongPass1!"))))
                    .andExpect(status().isUnauthorized());
        }

        // Valid login succeeds and resets failure counter
        mvc.perform(post("/api/auth/login")
                        .header("X-Forwarded-For", "198.51.100.11")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new LoginRequest("resetuser@example.com", "Secret12345!"))))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.data.accessToken").exists());

        // Subsequent 4 failures are allowed (still 401, not 429) because counter was reset
        for (int i = 0; i < 4; i++) {
            mvc.perform(post("/api/auth/login")
                            .header("X-Forwarded-For", "198.51.100.11")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new LoginRequest("resetuser@example.com", "WrongPass1!"))))
                    .andExpect(status().isUnauthorized());
        }
    }

    @Test
    @DisplayName("Unknown email is also rate-limited after 5 failed attempts (anti-enumeration)")
    void unknownEmailAlsoRateLimited() throws Exception {
        for (int i = 0; i < 5; i++) {
            mvc.perform(post("/api/auth/login")
                            .header("X-Forwarded-For", "198.51.100.12")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new LoginRequest("nobody@example.com", "WrongPass1!"))))
                    .andExpect(status().isUnauthorized());
        }

        mvc.perform(post("/api/auth/login")
                        .header("X-Forwarded-For", "198.51.100.12")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new LoginRequest("nobody@example.com", "WrongPass1!"))))
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"));
    }

    @Test
    @DisplayName("Password reset request returns 429 after 3 requests for the same email")
    void passwordResetRequestIsRateLimitedPerEmail() throws Exception {
        for (int i = 0; i < 3; i++) {
            mvc.perform(post("/api/auth/password-reset/request")
                            .header("X-Forwarded-For", "198.51.100.20")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new RequestPasswordResetRequest("target@example.com"))))
                    .andExpect(status().isOk());
        }

        mvc.perform(post("/api/auth/password-reset/request")
                        .header("X-Forwarded-For", "198.51.100.20")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new RequestPasswordResetRequest("target@example.com"))))
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"))
                .andExpect(jsonPath("$.status").value(429))
                .andExpect(jsonPath("$.message", containsStringIgnoringCase("too many password reset requests")));
    }

    @Test
    @DisplayName("Password reset request returns 429 after 10 requests from the same IP across different emails")
    void passwordResetRequestIsRateLimitedPerIp() throws Exception {
        for (int i = 0; i < 10; i++) {
            mvc.perform(post("/api/auth/password-reset/request")
                            .header("X-Forwarded-For", "203.0.113.50")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new RequestPasswordResetRequest("user" + i + "@example.com"))))
                    .andExpect(status().isOk());
        }

        mvc.perform(post("/api/auth/password-reset/request")
                        .header("X-Forwarded-For", "203.0.113.50")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new RequestPasswordResetRequest("user11@example.com"))))
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"));
    }

    @Test
    @DisplayName("Password reset OTP request returns 429 after 3 requests for the same email")
    void passwordResetOtpRequestIsRateLimitedPerEmail() throws Exception {
        for (int i = 0; i < 3; i++) {
            mvc.perform(post("/api/auth/password-reset/otp-request")
                            .header("X-Forwarded-For", "198.51.100.30")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(json(new RequestPasswordResetRequest("otp-target@example.com"))))
                    .andExpect(status().isOk());
        }

        mvc.perform(post("/api/auth/password-reset/otp-request")
                        .header("X-Forwarded-For", "198.51.100.30")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(json(new RequestPasswordResetRequest("otp-target@example.com"))))
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"));
    }
}

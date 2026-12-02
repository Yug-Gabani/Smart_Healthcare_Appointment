package com.group6.healthcare.auth.controller;

import com.group6.healthcare.auth.dto.ConfirmPasswordResetOtpRequest;
import com.group6.healthcare.auth.dto.ConfirmPasswordResetRequest;
import com.group6.healthcare.auth.dto.InstantPasswordResetRequest;
import com.group6.healthcare.auth.dto.LoginRequest;
import com.group6.healthcare.auth.dto.MeResponse;
import com.group6.healthcare.auth.dto.RefreshRequest;
import com.group6.healthcare.auth.dto.RegisterRequest;
import com.group6.healthcare.auth.dto.RequestPasswordResetRequest;
import com.group6.healthcare.auth.dto.TokenResponse;
import com.group6.healthcare.auth.dto.VerifyPasswordResetOtpRequest;
import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.auth.service.AuthRateLimitService;
import com.group6.healthcare.auth.service.AuthService;
import com.group6.healthcare.auth.service.PasswordResetService;
import com.group6.healthcare.common.dto.ApiResponse;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.user.repository.UserRepository;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/auth")
@Tag(name = "Auth", description = "Registration, login, refresh, logout")
public class AuthController {

    private final AuthService authService;
    private final PasswordResetService passwordResetService;
    private final AuthRateLimitService authRateLimitService;
    private final UserRepository userRepository;

    public AuthController(AuthService authService,
                          PasswordResetService passwordResetService,
                          AuthRateLimitService authRateLimitService,
                          UserRepository userRepository) {
        this.authService = authService;
        this.passwordResetService = passwordResetService;
        this.authRateLimitService = authRateLimitService;
        this.userRepository = userRepository;
    }

    @PostMapping("/register")
    @Operation(summary = "Create a new account (FR-01)")
    public ResponseEntity<ApiResponse<TokenResponse>> register(@Valid @RequestBody RegisterRequest req) {
        TokenResponse tokens = authService.register(req);
        return ResponseEntity.status(HttpStatus.CREATED).body(ApiResponse.ok(tokens, "Account created"));
    }

    @PostMapping("/login")
    @Operation(summary = "Authenticate and receive JWT + refresh token (FR-01)")
    public ApiResponse<TokenResponse> login(@Valid @RequestBody LoginRequest req,
                                            HttpServletRequest httpRequest) {
        return ApiResponse.ok(authService.login(req, extractClientIp(httpRequest)));
    }

    @PostMapping("/refresh")
    @Operation(summary = "Exchange a refresh token for a new access token")
    public ApiResponse<TokenResponse> refresh(@Valid @RequestBody RefreshRequest req) {
        return ApiResponse.ok(authService.refresh(req.refreshToken()));
    }

    @PostMapping("/logout")
    @Operation(summary = "Revoke all refresh tokens for the current user (FR-01)")
    @SecurityRequirement(name = "bearerAuth")
    public ResponseEntity<Void> logout(@AuthenticationPrincipal AppUserPrincipal principal) {
        authService.logout(principal.getId());
        return ResponseEntity.noContent().build();
    }

    @PostMapping("/password-reset/request")
    @Operation(summary = "Request a password reset email (FR-01). " +
            "Always returns 200 OK — the response body never reveals whether the email " +
            "exists, to prevent account enumeration.")
    public ApiResponse<Void> requestPasswordReset(@Valid @RequestBody RequestPasswordResetRequest req,
                                                  HttpServletRequest httpRequest) {
        authRateLimitService.checkPasswordResetAllowed(req.email(), extractClientIp(httpRequest));
        passwordResetService.requestReset(req.email());
        return ApiResponse.ok(null, "If that email is registered, a reset link has been sent.");
    }

    @PostMapping("/password-reset/confirm")
    @Operation(summary = "Complete a password reset using a token from email (FR-01). " +
            "On success all other sessions for this user are revoked.")
    public ApiResponse<Void> confirmPasswordReset(@Valid @RequestBody ConfirmPasswordResetRequest req) {
        passwordResetService.confirmReset(req.token(), req.newPassword());
        return ApiResponse.ok(null, "Password updated. You can now log in with the new password.");
    }

    @PostMapping("/password-reset/otp-request")
    @Operation(summary = "Send a 6-digit OTP to the registered user's email for password reset.")
    public ApiResponse<Void> requestPasswordResetOtp(@Valid @RequestBody RequestPasswordResetRequest req,
                                                     HttpServletRequest httpRequest) {
        authRateLimitService.checkPasswordResetAllowed(req.email(), extractClientIp(httpRequest));
        passwordResetService.requestOtpReset(req.email());
        return ApiResponse.ok(null, "If that email is registered, a 6-digit OTP has been sent.");
    }

    @PostMapping("/password-reset/verify-otp")
    @Operation(summary = "Validate a 6-digit password reset OTP.")
    public ApiResponse<Void> verifyPasswordResetOtp(@Valid @RequestBody VerifyPasswordResetOtpRequest req) {
        passwordResetService.verifyOtp(req.email(), req.otp());
        return ApiResponse.ok(null, "OTP verified.");
    }

    @PostMapping("/password-reset/confirm-otp")
    @Operation(summary = "Complete a password reset using email + 6-digit OTP.")
    public ApiResponse<Void> confirmPasswordResetOtp(@Valid @RequestBody ConfirmPasswordResetOtpRequest req) {
        passwordResetService.confirmOtpReset(req.email(), req.otp(), req.newPassword());
        return ApiResponse.ok(null, "Password updated. You can now log in with the new password.");
    }

    @PostMapping("/password-reset/instant")
    @Operation(summary = "Instant password reset for registered accounts when enabled.")
    public ApiResponse<Void> instantPasswordReset(@Valid @RequestBody InstantPasswordResetRequest req) {
        passwordResetService.instantReset(req.email(), req.newPassword());
        return ApiResponse.ok(null, "Password updated instantly. You can now log in.");
    }

    @GetMapping("/me")
    @Operation(summary = "Return the authenticated user's profile")
    @SecurityRequirement(name = "bearerAuth")
    public ApiResponse<MeResponse> me(@AuthenticationPrincipal AppUserPrincipal principal) {
        var user = userRepository.findById(principal.getId())
                .orElseThrow(() -> new ResourceNotFoundException("User", principal.getId()));
        return ApiResponse.ok(new MeResponse(
                user.getId(), user.getEmail(), user.getFullName(), user.getPhone(), user.getRole()));
    }

    private String extractClientIp(HttpServletRequest request) {
        String forwarded = request.getHeader("X-Forwarded-For");
        if (forwarded != null && !forwarded.isBlank()) {
            int comma = forwarded.indexOf(',');
            return (comma > 0 ? forwarded.substring(0, comma) : forwarded).trim();
        }
        return request.getRemoteAddr();
    }
}

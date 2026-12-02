package com.group6.healthcare.auth.service;

import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.time.OffsetDateTime;
import java.util.HexFormat;

/**
 * Self-service password reset.
 *
 * <p>Design notes:</p>
 * <ul>
 *   <li>The plaintext reset token is sent to the user's email. Only its SHA-256 hash
 *       is stored, so a leaked database row cannot be replayed.</li>
 *   <li>Requesting a reset for an unknown email returns success without sending mail —
 *       this prevents account-enumeration via the reset endpoint.</li>
 *   <li>Successful confirmation invalidates every outstanding refresh token for the
 *       user, forcing other sessions to re-authenticate with the new password.</li>
 *   <li>Tokens are single-use and expire after {@code app.security.password-reset.
 *       validity-minutes} (default 60).</li>
 * </ul>
 */
@Service
public class PasswordResetService {

    private static final Logger log = LoggerFactory.getLogger(PasswordResetService.class);

    private final UserRepository userRepository;
    private final PasswordResetTokenRepository tokenRepository;
    private final RefreshTokenRepository refreshTokenRepository;
    private final PasswordEncoder passwordEncoder;
    private final AuthEmailService authEmailService;
    private final SecureRandom random = new SecureRandom();

    @Value("${app.security.password-reset.validity-minutes:60}")
    private int validityMinutes;

    @Value("${app.security.password-reset.otp-validity-minutes:10}")
    private int otpValidityMinutes;

    @Value("${app.security.password-reset.instant-reset-enabled:true}")
    private boolean instantResetEnabled;

    public PasswordResetService(UserRepository userRepository,
                                PasswordResetTokenRepository tokenRepository,
                                RefreshTokenRepository refreshTokenRepository,
                                PasswordEncoder passwordEncoder,
                                AuthEmailService authEmailService) {
        this.userRepository = userRepository;
        this.tokenRepository = tokenRepository;
        this.refreshTokenRepository = refreshTokenRepository;
        this.passwordEncoder = passwordEncoder;
        this.authEmailService = authEmailService;
    }

    /**
     * Start a password-reset flow. Deliberately returns success for unknown emails to
     * prevent account enumeration; the caller only ever sees "if that email exists we
     * sent a link."
     */
    @Transactional
    public void requestReset(String email) {
        var userOpt = userRepository.findByEmailIgnoreCase(email);
        if (userOpt.isEmpty()) {
            log.warn("Password reset requested for email '{}', but this email is NOT registered in the database.", email);
            return;
        }
        User user = userOpt.get();
        if (!user.isEnabled() || user.isDeleted()) {
            log.info("Password reset requested for deactivated account id={} (returning silent success)",
                    user.getId());
            return;
        }

        OffsetDateTime now = OffsetDateTime.now();
        tokenRepository.invalidateActiveTokensForUser(user.getId(), now);

        String rawToken = newToken();
        PasswordResetToken row = PasswordResetToken.builder()
                .userId(user.getId())
                .tokenHash(sha256(rawToken))
                .expiresAt(now.plusMinutes(validityMinutes))
                .build();
        tokenRepository.save(row);

        authEmailService.sendPasswordResetEmail(user, rawToken, validityMinutes);
    }

    /**
     * Complete a password reset. The token is validated, marked used, the user's
     * password is replaced, and all refresh tokens are revoked so existing sessions
     * cannot keep using stale credentials.
     */
    @Transactional
    public void confirmReset(String rawToken, String newPassword) {
        String hash = sha256(rawToken);
        PasswordResetToken row = tokenRepository.findByTokenHash(hash)
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired reset link"));
        if (!row.isUsable()) {
            throw new BusinessRuleException("Invalid or expired reset link");
        }

        User user = userRepository.findById(row.getUserId())
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired reset link"));
        if (!user.isEnabled() || user.isDeleted()) {
            throw new BusinessRuleException("Account is deactivated");
        }

        user.setPasswordHash(passwordEncoder.encode(newPassword));
        userRepository.save(user);

        row.setUsedAt(OffsetDateTime.now());
        tokenRepository.save(row);

        refreshTokenRepository.revokeAllForUser(user.getId());
        log.info("Password reset completed for user id={}", user.getId());
    }

    /**
     * Send a 6-digit OTP to the registered user's email. Preserves anti-enumeration
     * on the response while logging clearly for local/dev testing.
     */
    @Transactional
    public void requestOtpReset(String email) {
        var userOpt = userRepository.findByEmailIgnoreCase(email);
        if (userOpt.isEmpty()) {
            log.warn("Password reset OTP requested for unregistered email '{}'.", email);
            return;
        }
        User user = userOpt.get();
        if (!user.isEnabled() || user.isDeleted()) {
            log.info("Password reset OTP requested for deactivated account id={}", user.getId());
            return;
        }

        OffsetDateTime now = OffsetDateTime.now();
        tokenRepository.invalidateActiveTokensForUser(user.getId(), now);

        String otp = String.format("%06d", random.nextInt(1_000_000));
        PasswordResetToken row = PasswordResetToken.builder()
                .userId(user.getId())
                .tokenHash(sha256(user.getId() + ":" + otp))
                .expiresAt(now.plusMinutes(otpValidityMinutes))
                .build();
        tokenRepository.save(row);

        authEmailService.sendPasswordResetOtpEmail(user, otp, otpValidityMinutes);
    }

    /**
     * Validate a 6-digit OTP without consuming it yet so the UI can advance to the
     * new-password step only after OTP verification succeeds.
     */
    @Transactional(readOnly = true)
    public void verifyOtp(String email, String otp) {
        User user = userRepository.findByEmailIgnoreCase(email)
                .filter(u -> u.isEnabled() && !u.isDeleted())
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired OTP"));
        String hash = sha256(user.getId() + ":" + otp.trim());
        PasswordResetToken row = tokenRepository.findByTokenHash(hash)
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired OTP"));
        if (!row.isUsable()) {
            throw new BusinessRuleException("Invalid or expired OTP");
        }
    }

    /**
     * Verify the 6-digit OTP, update the password, consume the token, and revoke
     * all active refresh tokens.
     */
    @Transactional
    public void confirmOtpReset(String email, String otp, String newPassword) {
        User user = userRepository.findByEmailIgnoreCase(email)
                .filter(u -> u.isEnabled() && !u.isDeleted())
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired OTP"));
        String hash = sha256(user.getId() + ":" + otp.trim());
        PasswordResetToken row = tokenRepository.findByTokenHash(hash)
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired OTP"));
        if (!row.isUsable()) {
            throw new BusinessRuleException("Invalid or expired OTP");
        }

        OffsetDateTime now = OffsetDateTime.now();
        user.setPasswordHash(passwordEncoder.encode(newPassword));
        userRepository.save(user);

        row.setUsedAt(now);
        tokenRepository.save(row);

        refreshTokenRepository.revokeAllForUser(user.getId());
        log.info("Password reset via OTP completed for user id={}", user.getId());
    }

    /**
     * Instant password reset path (configurable via app.security.password-reset.instant-reset-enabled).
     */
    @Transactional
    public void instantReset(String email, String newPassword) {
        if (!instantResetEnabled) {
            throw new BusinessRuleException("Instant password reset is disabled. Please use Email OTP.");
        }
        User user = userRepository.findByEmailIgnoreCase(email)
                .filter(u -> u.isEnabled() && !u.isDeleted())
                .orElseThrow(() -> new BusinessRuleException("No active account found for that email"));

        OffsetDateTime now = OffsetDateTime.now();
        tokenRepository.invalidateActiveTokensForUser(user.getId(), now);

        user.setPasswordHash(passwordEncoder.encode(newPassword));
        userRepository.save(user);

        refreshTokenRepository.revokeAllForUser(user.getId());
        log.info("Instant password reset completed for user id={}", user.getId());
    }

    // ---------- helpers ----------

    private String newToken() {
        // 32 random bytes => 64-char hex. Enough entropy that guessing is infeasible
        // and short enough that the full token still fits comfortably in a URL.
        byte[] bytes = new byte[32];
        random.nextBytes(bytes);
        return HexFormat.of().formatHex(bytes);
    }

    private String sha256(String input) {
        return sha256(input, "SHA-256");
    }

    String sha256(String input, String algorithm) {
        try {
            MessageDigest md = MessageDigest.getInstance(algorithm);
            byte[] digest = md.digest(input.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(digest);
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException("SHA-256 unavailable", e);
        }
    }
}

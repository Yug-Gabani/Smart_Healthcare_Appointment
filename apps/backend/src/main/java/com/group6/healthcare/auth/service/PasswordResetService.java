package com.group6.healthcare.auth.service;

import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.repository.PasswordResetTokenRepository;
import com.group6.healthcare.auth.repository.RefreshTokenRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.time.Duration;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.util.HexFormat;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Self-service password reset.
 *
 * <p>Design notes:</p>
 * <ul>
 *   <li>Email-link tokens store only their SHA-256 hash in PostgreSQL.</li>
 *   <li>6-digit OTP resets store only a SHA-256 hash + attempt counter in Redis with
 *       automatic TTL expiration (with an in-memory TTL fallback when Redis is offline),
 *       so invalid/expired OTP lookups never touch PostgreSQL and stale OTPs expire
 *       automatically without database cleanup.</li>
 *   <li>Requesting a reset for an unknown email returns success without sending mail —
 *       this prevents account-enumeration via the reset endpoints.</li>
 *   <li>Successful confirmation invalidates every outstanding refresh token for the
 *       user, forcing other sessions to re-authenticate with the new password.</li>
 * </ul>
 */
@Service
public class PasswordResetService {

    private static final Logger log = LoggerFactory.getLogger(PasswordResetService.class);
    private static final String OTP_KEY_PREFIX = "auth:pwd-otp:";

    private final UserRepository userRepository;
    private final PasswordResetTokenRepository tokenRepository;
    private final RefreshTokenRepository refreshTokenRepository;
    private final PasswordEncoder passwordEncoder;
    private final AuthEmailService authEmailService;
    private final SecureRandom random = new SecureRandom();

    @Autowired(required = false)
    private StringRedisTemplate redisTemplate;

    private record LocalOtpEntry(String otpHash, int attempts, Instant expiresAt) {}
    private record CachedOtpRecord(String otpHash, int attempts, Duration remainingTtl) {}

    private final Map<String, LocalOtpEntry> localOtpStore = new ConcurrentHashMap<>();

    @Value("${app.security.password-reset.validity-minutes:60}")
    private int validityMinutes = 60;

    @Value("${app.security.password-reset.otp-validity-minutes:10}")
    private int otpValidityMinutes = 10;

    @Value("${app.security.password-reset.otp-max-attempts:5}")
    private int otpMaxAttempts = 5;

    @Value("${app.security.password-reset.instant-reset-enabled:true}")
    private boolean instantResetEnabled = true;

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
     * Start a password-reset link flow. Deliberately returns success for unknown emails
     * to prevent account enumeration.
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
     * Complete a password reset via email link token.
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
        deleteOtp(normalizeEmail(user.getEmail()));

        refreshTokenRepository.revokeAllForUser(user.getId());
        log.info("Password reset completed for user id={}", user.getId());
    }

    /**
     * Generate a random 6-digit OTP, cache its SHA-256 hash in Redis with TTL, and email it.
     * Preserves anti-enumeration on unknown/deactivated accounts.
     */
    @Transactional(readOnly = true)
    public void requestOtpReset(String email) {
        String normalizedEmail = normalizeEmail(email);
        if (normalizedEmail.isEmpty()) {
            return;
        }
        var userOpt = userRepository.findByEmailIgnoreCase(normalizedEmail);
        if (userOpt.isEmpty()) {
            log.warn("Password reset OTP requested for unregistered email '{}'.", normalizedEmail);
            return;
        }
        User user = userOpt.get();
        if (!user.isEnabled() || user.isDeleted()) {
            log.info("Password reset OTP requested for deactivated account id={}", user.getId());
            return;
        }

        String otp = String.format("%06d", random.nextInt(1_000_000));
        String otpHash = sha256(normalizedEmail + ":" + otp);
        Duration ttl = Duration.ofMinutes(Math.max(1, otpValidityMinutes));
        storeOtp(normalizedEmail, otpHash, ttl);

        authEmailService.sendPasswordResetOtpEmail(user, otp, otpValidityMinutes);
    }

    /**
     * Validate a 6-digit OTP directly against Redis cache without hitting PostgreSQL.
     * Does not consume the OTP so the UI can advance to the new-password form.
     */
    public void verifyOtp(String email, String otp) {
        String normalizedEmail = normalizeEmail(email);
        String trimmedOtp = otp == null ? "" : otp.trim();
        if (normalizedEmail.isEmpty() || trimmedOtp.isEmpty()) {
            throw new BusinessRuleException("Invalid or expired OTP");
        }
        validateCachedOtp(normalizedEmail, trimmedOtp);
    }

    /**
     * Verify the 6-digit OTP against Redis first (zero DB work on invalid/expired codes),
     * consume the OTP, update the password, and revoke all active refresh tokens.
     */
    @Transactional
    public void confirmOtpReset(String email, String otp, String newPassword) {
        String normalizedEmail = normalizeEmail(email);
        String trimmedOtp = otp == null ? "" : otp.trim();
        if (normalizedEmail.isEmpty() || trimmedOtp.isEmpty()) {
            throw new BusinessRuleException("Invalid or expired OTP");
        }

        validateCachedOtp(normalizedEmail, trimmedOtp);

        User user = userRepository.findByEmailIgnoreCase(normalizedEmail)
                .filter(u -> u.isEnabled() && !u.isDeleted())
                .orElseThrow(() -> new BusinessRuleException("Invalid or expired OTP"));

        deleteOtp(normalizedEmail);

        user.setPasswordHash(passwordEncoder.encode(newPassword));
        userRepository.save(user);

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
        String normalizedEmail = normalizeEmail(email);
        User user = userRepository.findByEmailIgnoreCase(normalizedEmail)
                .filter(u -> u.isEnabled() && !u.isDeleted())
                .orElseThrow(() -> new BusinessRuleException("No active account found for that email"));

        OffsetDateTime now = OffsetDateTime.now();
        tokenRepository.invalidateActiveTokensForUser(user.getId(), now);
        deleteOtp(normalizedEmail);

        user.setPasswordHash(passwordEncoder.encode(newPassword));
        userRepository.save(user);

        refreshTokenRepository.revokeAllForUser(user.getId());
        log.info("Instant password reset completed for user id={}", user.getId());
    }

    // ---------- Redis + TTL cache helpers (with resilient in-memory fallback) ----------

    private void validateCachedOtp(String normalizedEmail, String trimmedOtp) {
        CachedOtpRecord cached = getOtp(normalizedEmail);
        if (cached == null) {
            throw new BusinessRuleException("Invalid or expired OTP");
        }

        String candidateHash = sha256(normalizedEmail + ":" + trimmedOtp);
        boolean matched = MessageDigest.isEqual(
                candidateHash.getBytes(StandardCharsets.UTF_8),
                cached.otpHash().getBytes(StandardCharsets.UTF_8)
        );
        if (!matched) {
            int nextAttempts = cached.attempts() + 1;
            if (nextAttempts >= Math.max(1, otpMaxAttempts)) {
                deleteOtp(normalizedEmail);
                log.warn("OTP invalidated after {} failed verification attempts for '{}'", nextAttempts, normalizedEmail);
            } else {
                updateOtpAttempts(normalizedEmail, cached.otpHash(), nextAttempts, cached.remainingTtl());
            }
            throw new BusinessRuleException("Invalid or expired OTP");
        }
    }

    private void storeOtp(String normalizedEmail, String otpHash, Duration ttl) {
        String key = OTP_KEY_PREFIX + normalizedEmail;
        String payload = otpHash + ":0";
        if (redisTemplate != null) {
            try {
                redisTemplate.opsForValue().set(key, payload, ttl);
                return;
            } catch (Exception ex) {
                log.debug("Redis unavailable storing OTP for {}, using in-memory fallback: {}", normalizedEmail, ex.getMessage());
            }
        }
        evictExpiredLocalOtps();
        localOtpStore.put(key, new LocalOtpEntry(otpHash, 0, Instant.now().plus(ttl)));
    }

    private void updateOtpAttempts(String normalizedEmail, String otpHash, int attempts, Duration remainingTtl) {
        String key = OTP_KEY_PREFIX + normalizedEmail;
        Duration effectiveTtl = (remainingTtl != null && !remainingTtl.isNegative() && !remainingTtl.isZero())
                ? remainingTtl
                : Duration.ofMinutes(Math.max(1, otpValidityMinutes));
        if (redisTemplate != null) {
            try {
                redisTemplate.opsForValue().set(key, otpHash + ":" + attempts, effectiveTtl);
                return;
            } catch (Exception ex) {
                log.debug("Redis unavailable updating OTP attempts for {}: {}", normalizedEmail, ex.getMessage());
            }
        }
        localOtpStore.computeIfPresent(key, (k, existing) -> new LocalOtpEntry(otpHash, attempts, existing.expiresAt()));
    }

    private CachedOtpRecord getOtp(String normalizedEmail) {
        String key = OTP_KEY_PREFIX + normalizedEmail;
        if (redisTemplate != null) {
            try {
                String raw = redisTemplate.opsForValue().get(key);
                if (raw == null) {
                    return null;
                }
                int sep = raw.lastIndexOf(':');
                if (sep <= 0 || sep == raw.length() - 1) {
                    deleteOtp(normalizedEmail);
                    return null;
                }
                String hash = raw.substring(0, sep);
                int attempts = Integer.parseInt(raw.substring(sep + 1));
                Long expireSeconds = redisTemplate.getExpire(key);
                Duration remaining = (expireSeconds != null && expireSeconds > 0)
                        ? Duration.ofSeconds(expireSeconds)
                        : Duration.ofMinutes(Math.max(1, otpValidityMinutes));
                return new CachedOtpRecord(hash, attempts, remaining);
            } catch (Exception ex) {
                log.debug("Redis unavailable reading OTP for {}, checking in-memory fallback: {}", normalizedEmail, ex.getMessage());
            }
        }

        LocalOtpEntry local = localOtpStore.get(key);
        if (local == null) {
            return null;
        }
        if (Instant.now().isAfter(local.expiresAt())) {
            localOtpStore.remove(key, local);
            return null;
        }
        return new CachedOtpRecord(local.otpHash(), local.attempts(), Duration.between(Instant.now(), local.expiresAt()));
    }

    private void deleteOtp(String normalizedEmail) {
        if (normalizedEmail.isEmpty()) {
            return;
        }
        String key = OTP_KEY_PREFIX + normalizedEmail;
        if (redisTemplate != null) {
            try {
                redisTemplate.delete(key);
            } catch (Exception ex) {
                log.debug("Redis unavailable deleting OTP for {}: {}", normalizedEmail, ex.getMessage());
            }
        }
        localOtpStore.remove(key);
    }

    private void evictExpiredLocalOtps() {
        if (localOtpStore.size() > 5000) {
            Instant now = Instant.now();
            localOtpStore.entrySet().removeIf(entry -> now.isAfter(entry.getValue().expiresAt()));
        }
    }

    private String normalizeEmail(String email) {
        return email == null ? "" : email.trim().toLowerCase(Locale.ROOT);
    }

    private String newToken() {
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

package com.group6.healthcare.auth.service;

import com.group6.healthcare.common.exception.RateLimitExceededException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;

import java.time.Duration;
import java.time.Instant;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Brute-force protection and rate limiting for authentication endpoints:
 * <ul>
 *   <li>{@code POST /api/auth/login}: per-email consecutive failure lockout and per-IP request cap.</li>
 *   <li>{@code POST /api/auth/password-reset/request}: per-email and per-IP request cap.</li>
 * </ul>
 *
 * <p>Uses Redis when available and falls back seamlessly to a thread-safe in-memory
 * store when Redis is offline (e.g. local dev or H2 CI test profile).</p>
 */
@Service
public class AuthRateLimitService {

    private static final Logger log = LoggerFactory.getLogger(AuthRateLimitService.class);

    private static final String LOGIN_EMAIL_PREFIX = "auth:rl:login:email:";
    private static final String LOGIN_IP_PREFIX = "auth:rl:login:ip:";
    private static final String RESET_EMAIL_PREFIX = "auth:rl:reset:email:";
    private static final String RESET_IP_PREFIX = "auth:rl:reset:ip:";

    @Autowired(required = false)
    private StringRedisTemplate redisTemplate;

    @Value("${app.security.rate-limit.login.max-failed-attempts:5}")
    private int loginMaxFailedAttempts;

    @Value("${app.security.rate-limit.login.lockout-minutes:15}")
    private int loginLockoutMinutes;

    @Value("${app.security.rate-limit.login.ip-max-attempts:30}")
    private int loginIpMaxAttempts;

    @Value("${app.security.rate-limit.login.ip-window-minutes:15}")
    private int loginIpWindowMinutes;

    @Value("${app.security.rate-limit.password-reset.max-attempts-per-email:3}")
    private int resetMaxPerEmail;

    @Value("${app.security.rate-limit.password-reset.max-attempts-per-ip:10}")
    private int resetMaxPerIp;

    @Value("${app.security.rate-limit.password-reset.window-minutes:15}")
    private int resetWindowMinutes;

    private static final class LocalCounter {
        volatile long count;
        final Instant expiresAt;

        LocalCounter(long count, Instant expiresAt) {
            this.count = count;
            this.expiresAt = expiresAt;
        }
    }

    private final Map<String, LocalCounter> localStore = new ConcurrentHashMap<>();

    /**
     * Checks whether a login attempt is permitted for the given email and IP.
     * Throws {@link RateLimitExceededException} (HTTP 429) if the account is temporarily
     * locked out or the client IP exceeded the allowed request window.
     */
    public void checkLoginAllowed(String email, String clientIp) {
        String normalizedEmail = normalize(email);
        if (!normalizedEmail.isEmpty()) {
            String emailKey = LOGIN_EMAIL_PREFIX + normalizedEmail;
            long failed = getCount(emailKey);
            if (failed >= loginMaxFailedAttempts) {
                long retryAfter = Math.max(1L, getRemainingSeconds(emailKey, loginLockoutMinutes * 60L));
                log.warn("Login blocked (account lockout) for email='{}', failedAttempts={}", normalizedEmail, failed);
                throw new RateLimitExceededException(
                        "Too many failed login attempts. Please try again in " + formatWait(retryAfter) + ".",
                        retryAfter
                );
            }
        }

        String normalizedIp = normalize(clientIp);
        if (!normalizedIp.isEmpty()) {
            String ipKey = LOGIN_IP_PREFIX + normalizedIp;
            Duration window = Duration.ofMinutes(loginIpWindowMinutes);
            long ipCount = increment(ipKey, window);
            if (ipCount > loginIpMaxAttempts) {
                long retryAfter = Math.max(1L, getRemainingSeconds(ipKey, window.toSeconds()));
                log.warn("Login blocked (IP rate limit) for ip='{}', attempts={}", normalizedIp, ipCount);
                throw new RateLimitExceededException(
                        "Too many login requests from your network. Please try again in " + formatWait(retryAfter) + ".",
                        retryAfter
                );
            }
        }
    }

    /**
     * Records a failed login attempt for the given email.
     */
    public void recordLoginFailure(String email) {
        String normalizedEmail = normalize(email);
        if (normalizedEmail.isEmpty()) {
            return;
        }
        increment(LOGIN_EMAIL_PREFIX + normalizedEmail, Duration.ofMinutes(loginLockoutMinutes));
    }

    /**
     * Clears the failed login counter for the given email upon successful authentication.
     */
    public void recordLoginSuccess(String email) {
        String normalizedEmail = normalize(email);
        if (normalizedEmail.isEmpty()) {
            return;
        }
        delete(LOGIN_EMAIL_PREFIX + normalizedEmail);
    }

    /**
     * Checks and records a password reset request for the given email and IP.
     * Throws {@link RateLimitExceededException} (HTTP 429) if either threshold is exceeded.
     */
    public void checkPasswordResetAllowed(String email, String clientIp) {
        Duration window = Duration.ofMinutes(resetWindowMinutes);

        String normalizedEmail = normalize(email);
        if (!normalizedEmail.isEmpty()) {
            String emailKey = RESET_EMAIL_PREFIX + normalizedEmail;
            long count = increment(emailKey, window);
            if (count > resetMaxPerEmail) {
                long retryAfter = Math.max(1L, getRemainingSeconds(emailKey, window.toSeconds()));
                log.warn("Password reset rate-limited for email='{}', attempts={}", normalizedEmail, count);
                throw new RateLimitExceededException(
                        "Too many password reset requests. Please try again in " + formatWait(retryAfter) + ".",
                        retryAfter
                );
            }
        }

        String normalizedIp = normalize(clientIp);
        if (!normalizedIp.isEmpty()) {
            String ipKey = RESET_IP_PREFIX + normalizedIp;
            long count = increment(ipKey, window);
            if (count > resetMaxPerIp) {
                long retryAfter = Math.max(1L, getRemainingSeconds(ipKey, window.toSeconds()));
                log.warn("Password reset rate-limited for ip='{}', attempts={}", normalizedIp, count);
                throw new RateLimitExceededException(
                        "Too many password reset requests from your network. Please try again in " + formatWait(retryAfter) + ".",
                        retryAfter
                );
            }
        }
    }

    /**
     * Clears all rate-limit counters (intended for test isolation).
     */
    public void clearAll() {
        if (redisTemplate != null) {
            try {
                var keys = redisTemplate.keys("auth:rl:*");
                if (keys != null && !keys.isEmpty()) {
                    redisTemplate.delete(keys);
                }
            } catch (Exception e) {
                log.debug("Redis unavailable during clearAll(): {}", e.getMessage());
            }
        }
        localStore.clear();
    }

    // ---------- internal storage helpers (Redis with in-memory fallback) ----------

    private long getCount(String key) {
        if (redisTemplate != null) {
            try {
                String val = redisTemplate.opsForValue().get(key);
                return val == null ? 0L : Long.parseLong(val);
            } catch (Exception e) {
                log.debug("Redis unavailable for getCount({}), using in-memory fallback: {}", key, e.getMessage());
            }
        }
        LocalCounter entry = localStore.get(key);
        if (entry == null) {
            return 0L;
        }
        synchronized (entry) {
            if (Instant.now().isAfter(entry.expiresAt)) {
                localStore.remove(key, entry);
                return 0L;
            }
            return entry.count;
        }
    }

    private long increment(String key, Duration ttl) {
        if (redisTemplate != null) {
            try {
                Long val = redisTemplate.opsForValue().increment(key);
                if (val != null && val == 1L) {
                    redisTemplate.expire(key, ttl);
                }
                if (val != null) {
                    return val;
                }
            } catch (Exception e) {
                log.debug("Redis unavailable for increment({}), using in-memory fallback: {}", key, e.getMessage());
            }
        }
        evictExpiredIfNeeded();
        Instant now = Instant.now();
        LocalCounter counter = localStore.compute(key, (k, existing) -> {
            if (existing == null || now.isAfter(existing.expiresAt)) {
                return new LocalCounter(1L, now.plus(ttl));
            }
            existing.count += 1L;
            return existing;
        });
        return counter.count;
    }

    private long getRemainingSeconds(String key, long defaultSeconds) {
        if (redisTemplate != null) {
            try {
                Long ttl = redisTemplate.getExpire(key);
                if (ttl != null && ttl > 0) {
                    return ttl;
                }
            } catch (Exception e) {
                log.debug("Redis unavailable for getExpire({}), using in-memory fallback: {}", key, e.getMessage());
            }
        }
        LocalCounter entry = localStore.get(key);
        if (entry == null) {
            return defaultSeconds;
        }
        long remaining = Duration.between(Instant.now(), entry.expiresAt).toSeconds();
        return remaining > 0 ? remaining : defaultSeconds;
    }

    private void delete(String key) {
        if (redisTemplate != null) {
            try {
                redisTemplate.delete(key);
            } catch (Exception e) {
                log.debug("Redis unavailable for delete({}), using in-memory fallback: {}", key, e.getMessage());
            }
        }
        localStore.remove(key);
    }

    private void evictExpiredIfNeeded() {
        if (localStore.size() > 5000) {
            Instant now = Instant.now();
            localStore.entrySet().removeIf(e -> now.isAfter(e.getValue().expiresAt));
        }
    }

    private String normalize(String value) {
        return value == null ? "" : value.trim().toLowerCase(Locale.ROOT);
    }

    private String formatWait(long seconds) {
        if (seconds < 60) {
            return seconds + " seconds";
        }
        long minutes = (seconds + 59) / 60;
        return minutes == 1 ? "1 minute" : minutes + " minutes";
    }
}

package com.group6.healthcare.auth.service;

import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThat;

class LoginRateLimiterTest {

    @Test
    void blocksAfterMaxFailedAttemptsAndResetsOnSuccess() {
        LoginRateLimiter limiter = new LoginRateLimiter();

        assertThat(limiter.isBlocked(null)).isFalse();
        assertThat(limiter.isBlocked("   ")).isFalse();
        limiter.recordFailure(null);
        limiter.reset(" ");

        for (int i = 0; i < LoginRateLimiter.MAX_FAILED_ATTEMPTS - 1; i++) {
            limiter.recordFailure("User@Example.com");
            assertThat(limiter.isBlocked("user@example.com")).isFalse();
        }

        limiter.recordFailure("  USER@example.com ");
        assertThat(limiter.isBlocked("user@example.com")).isTrue();

        limiter.reset("user@example.com");
        assertThat(limiter.isBlocked("user@example.com")).isFalse();

        limiter.recordFailure("a@b.com");
        limiter.clearAll();
        assertThat(limiter.isBlocked("a@b.com")).isFalse();
    }
}


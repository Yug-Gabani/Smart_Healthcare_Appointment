package com.group6.healthcare.common.exception;

/**
 * Thrown when a client or account exceeds the allowed request rate on an
 * authentication endpoint. Mapped to HTTP 429 Too Many Requests with a
 * Retry-After header.
 */
public class RateLimitExceededException extends RuntimeException {

    private final long retryAfterSeconds;

    public RateLimitExceededException(String message, long retryAfterSeconds) {
        super(message);
        this.retryAfterSeconds = Math.max(1L, retryAfterSeconds);
    }

    public long getRetryAfterSeconds() {
        return retryAfterSeconds;
    }
}

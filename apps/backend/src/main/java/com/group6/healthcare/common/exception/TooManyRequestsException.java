package com.group6.healthcare.common.exception;

/**
 * Thrown when a client exceeds a configured rate limit (HTTP 429 Too Many Requests).
 */
public class TooManyRequestsException extends RuntimeException {
    public TooManyRequestsException(String message) {
        super(message);
    }
}


package com.group6.healthcare.auth.service;

import org.springframework.stereotype.Component;

import java.time.Duration;
import java.time.Instant;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Locale;
import java.util.concurrent.ConcurrentHashMap;

/**
 * In-memory sliding-window login failure tracker to protect accounts from brute-force attempts.
 */
@Component
public class LoginRateLimiter {

    public static final int MAX_FAILED_ATTEMPTS = 5;
    public static final Duration WINDOW = Duration.ofMinutes(15);

    private final ConcurrentHashMap<String, Deque<Instant>> failuresByKey = new ConcurrentHashMap<>();

    public boolean isBlocked(String email) {
        String key = normalize(email);
        if (key.isEmpty()) {
            return false;
        }
        Deque<Instant> queue = failuresByKey.get(key);
        if (queue == null) {
            return false;
        }
        synchronized (queue) {
            pruneOld(queue, Instant.now());
            return queue.size() >= MAX_FAILED_ATTEMPTS;
        }
    }

    public void recordFailure(String email) {
        String key = normalize(email);
        if (key.isEmpty()) {
            return;
        }
        Deque<Instant> queue = failuresByKey.computeIfAbsent(key, k -> new ArrayDeque<>());
        Instant now = Instant.now();
        synchronized (queue) {
            pruneOld(queue, now);
            queue.addLast(now);
        }
    }

    public void reset(String email) {
        String key = normalize(email);
        if (!key.isEmpty()) {
            failuresByKey.remove(key);
        }
    }

    public void clearAll() {
        failuresByKey.clear();
    }

    private void pruneOld(Deque<Instant> queue, Instant now) {
        Instant cutoff = now.minus(WINDOW);
        while (!queue.isEmpty() && queue.peekFirst().isBefore(cutoff)) {
            queue.removeFirst();
        }
    }

    private String normalize(String email) {
        return email == null ? "" : email.trim().toLowerCase(Locale.ROOT);
    }
}


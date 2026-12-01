package com.group6.healthcare.clinic.config;

import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;

/**
 * Tunables for the booking flow. Externalising these lets production harden
 * the payment gate on by default while tests and local dev harnesses can
 * turn it off without touching the service code.
 */
@Configuration
@ConfigurationProperties(prefix = "app.booking")
public class BookingProperties {

    /**
     * When true, {@code POST /api/v1/appointments} requires a PAID PaymentOrder
     * that belongs to the same patient and is not already linked to another
     * appointment. Off by default under the {@code test} profile so existing
     * unit tests that construct bookings without a payment order still run.
     */
    private boolean requirePaidOrder = true;

    /**
     * Minutes past the slot start time at which a BOOKED/CONFIRMED appointment
     * whose consult never happened is auto-marked EXPIRED by the lifecycle
     * scheduler. Matches the existing per-request fallback in AppointmentService.
     */
    private int expireGraceMinutes = 45;

    public boolean isRequirePaidOrder() { return requirePaidOrder; }
    public void setRequirePaidOrder(boolean requirePaidOrder) { this.requirePaidOrder = requirePaidOrder; }

    public int getExpireGraceMinutes() { return expireGraceMinutes; }
    public void setExpireGraceMinutes(int expireGraceMinutes) { this.expireGraceMinutes = expireGraceMinutes; }
}

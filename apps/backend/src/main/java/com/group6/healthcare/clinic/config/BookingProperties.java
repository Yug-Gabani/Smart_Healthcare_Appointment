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
    private int defaultWindowCapacity = 6;
    private int checkInOpenMinutesBeforeWindow = 15;
    private int checkInCloseMinutesAfterWindowStart = 30;
    private int doctorClaimTimeoutMinutes = 10;
    private int earlyInvitationExpiryMinutes = 5;

    public boolean isRequirePaidOrder() {
        return requirePaidOrder;
    }

    public void setRequirePaidOrder(boolean requirePaidOrder) {
        this.requirePaidOrder = requirePaidOrder;
    }

    public int getExpireGraceMinutes() {
        return expireGraceMinutes;
    }

    public void setExpireGraceMinutes(int expireGraceMinutes) {
        this.expireGraceMinutes = expireGraceMinutes;
    }

    public int getDefaultWindowCapacity() {
        return defaultWindowCapacity;
    }

    public void setDefaultWindowCapacity(int value) {
        this.defaultWindowCapacity = value;
    }

    public int getCheckInOpenMinutesBeforeWindow() {
        return checkInOpenMinutesBeforeWindow;
    }

    public void setCheckInOpenMinutesBeforeWindow(int value) {
        this.checkInOpenMinutesBeforeWindow = value;
    }

    public int getCheckInCloseMinutesAfterWindowStart() {
        return checkInCloseMinutesAfterWindowStart;
    }

    public void setCheckInCloseMinutesAfterWindowStart(int value) {
        this.checkInCloseMinutesAfterWindowStart = value;
    }

    public int getDoctorClaimTimeoutMinutes() {
        return doctorClaimTimeoutMinutes;
    }

    public void setDoctorClaimTimeoutMinutes(int value) {
        this.doctorClaimTimeoutMinutes = value;
    }

    public int getEarlyInvitationExpiryMinutes() {
        return earlyInvitationExpiryMinutes;
    }

    public void setEarlyInvitationExpiryMinutes(int value) {
        this.earlyInvitationExpiryMinutes = value;
    }
}

package com.group6.healthcare.clinic.dto;

import com.group6.healthcare.clinic.entity.ConsultationType;
import jakarta.validation.constraints.NotNull;

import java.util.List;
import java.util.UUID;

/**
 * Payload for {@code POST /api/v1/appointments}.
 *
 * <p>{@code paymentOrderId} ties the booking back to the {@code PaymentOrder} row
 * that was created for this checkout; the backend uses it to assert payment was
 * actually made for this patient before confirming the slot. It is nullable in
 * the DTO so the field can be omitted during tests and internal flows, but
 * {@code AppointmentService.book} rejects a missing value whenever the
 * {@code app.booking.require-paid-order} flag is on (default: true in prod).</p>
 */
public record BookAppointmentRequest(
        @NotNull UUID doctorId,
        @NotNull UUID slotId,
        UUID assessmentId,
        @NotNull ConsultationType consultationType,
        List<UUID> attachmentIds,
        UUID paymentOrderId
) {}

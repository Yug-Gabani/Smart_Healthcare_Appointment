package com.group6.healthcare.payment.dto;

import java.util.UUID;

/**
 * {@code paymentOrderId} is the DB id of the PaymentOrder row and is what the
 * booking endpoint's payment gate expects. It is included on every verify
 * response so the client can pass it straight into
 * {@code POST /api/v1/appointments} without a second lookup, including for
 * free-consultation and sandbox flows where verify auto-creates the order.
 */
public record VerifyPaymentResponse(
    String status,
    String razorpayOrderId,
    String razorpayPaymentId,
    UUID paymentOrderId
) {}

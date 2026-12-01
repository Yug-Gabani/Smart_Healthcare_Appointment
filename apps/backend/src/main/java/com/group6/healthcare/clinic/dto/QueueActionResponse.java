package com.group6.healthcare.clinic.dto;
import com.group6.healthcare.clinic.entity.*; import java.time.OffsetDateTime; import java.util.UUID;
public record QueueActionResponse(UUID appointmentId, QueueStatus queueStatus, OffsetDateTime checkedInAt, OffsetDateTime joinDeadline, String message) {}

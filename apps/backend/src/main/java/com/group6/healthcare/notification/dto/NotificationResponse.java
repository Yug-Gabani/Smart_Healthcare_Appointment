package com.group6.healthcare.notification.dto;

import com.group6.healthcare.notification.entity.NotificationType;

import java.time.OffsetDateTime;
import java.util.UUID;

public record NotificationResponse(
        UUID id,
        NotificationType type,
        String title,
        String message,
        String actionUrl,
        String referenceId,
        boolean read,
        OffsetDateTime createdAt
) {}

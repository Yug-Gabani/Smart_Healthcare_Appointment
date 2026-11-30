package com.group6.healthcare.notification.dto;

import java.util.List;

public record NotificationFeedResponse(
        List<NotificationResponse> notifications,
        long unreadCount
) {}

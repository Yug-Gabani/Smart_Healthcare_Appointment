package com.group6.healthcare.notification.controller;

import com.group6.healthcare.auth.service.AppUserPrincipal;
import com.group6.healthcare.common.dto.ApiResponse;
import com.group6.healthcare.notification.dto.NotificationFeedResponse;
import com.group6.healthcare.notification.dto.NotificationResponse;
import com.group6.healthcare.notification.service.UserNotificationService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.tags.Tag;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PatchMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.UUID;

@RestController
@RequestMapping("/api/v1/notifications")
@SecurityRequirement(name = "bearerAuth")
@Tag(name = "Notifications", description = "In-app and browser-push notification feed for authenticated users")
public class NotificationController {

    private final UserNotificationService notificationService;

    public NotificationController(UserNotificationService notificationService) {
        this.notificationService = notificationService;
    }

    @GetMapping
    @Operation(summary = "List recent notifications and unread count for the authenticated user")
    public ApiResponse<NotificationFeedResponse> list(
            @AuthenticationPrincipal AppUserPrincipal principal) {
        return ApiResponse.ok(notificationService.getFeedForUser(principal.getId()));
    }

    @PatchMapping("/{id}/read")
    @Operation(summary = "Mark a specific notification as read")
    public ApiResponse<NotificationResponse> markRead(
            @AuthenticationPrincipal AppUserPrincipal principal,
            @PathVariable UUID id) {
        return ApiResponse.ok(notificationService.markAsRead(principal.getId(), id));
    }

    @PatchMapping("/read-all")
    @Operation(summary = "Mark all notifications as read for the authenticated user")
    public ApiResponse<Integer> markAllRead(
            @AuthenticationPrincipal AppUserPrincipal principal) {
        return ApiResponse.ok(notificationService.markAllAsRead(principal.getId()), "All notifications marked as read");
    }
}

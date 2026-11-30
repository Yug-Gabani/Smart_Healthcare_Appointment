package com.group6.healthcare.notification.service;

import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.dto.NotificationFeedResponse;
import com.group6.healthcare.notification.dto.NotificationResponse;
import com.group6.healthcare.notification.entity.NotificationType;
import com.group6.healthcare.notification.entity.UserNotification;
import com.group6.healthcare.notification.repository.UserNotificationRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.UUID;

@Service
public class UserNotificationService {

    private static final Logger log = LoggerFactory.getLogger(UserNotificationService.class);

    private final UserNotificationRepository notificationRepository;

    public UserNotificationService(UserNotificationRepository notificationRepository) {
        this.notificationRepository = notificationRepository;
    }

    /**
     * Persist a notification for a target user. Safe to call from domain services;
     * failures are logged without breaking the parent clinical/order transaction.
     */
    @Transactional
    public NotificationResponse notify(
            UUID userId,
            NotificationType type,
            String title,
            String message,
            String actionUrl,
            String referenceId) {
        if (userId == null) {
            return null;
        }
        UserNotification saved = notificationRepository.save(UserNotification.builder()
                .userId(userId)
                .type(type)
                .title(title)
                .message(message)
                .actionUrl(actionUrl)
                .referenceId(referenceId)
                .read(false)
                .build());
        return toResponse(saved);
    }

    /**
     * Emit a notification only if one with the same (userId, type, referenceId) does not already exist.
     */
    @Transactional
    public NotificationResponse notifyOnce(
            UUID userId,
            NotificationType type,
            String title,
            String message,
            String actionUrl,
            String referenceId) {
        if (userId == null) return null;
        if (referenceId != null && notificationRepository.existsByUserIdAndTypeAndReferenceId(userId, type, referenceId)) {
            return null;
        }
        return notify(userId, type, title, message, actionUrl, referenceId);
    }

    @Transactional(readOnly = true)
    public NotificationFeedResponse getFeedForUser(UUID userId) {
        List<NotificationResponse> items = notificationRepository
                .findTop50ByUserIdOrderByCreatedAtDesc(userId)
                .stream()
                .map(this::toResponse)
                .toList();
        long unreadCount = notificationRepository.countByUserIdAndReadFalse(userId);
        return new NotificationFeedResponse(items, unreadCount);
    }

    @Transactional
    public NotificationResponse markAsRead(UUID userId, UUID notificationId) {
        UserNotification notification = notificationRepository.findById(notificationId)
                .orElseThrow(() -> new ResourceNotFoundException("Notification", notificationId));

        if (!notification.getUserId().equals(userId)) {
            throw new AccessDeniedException("Cannot access another user's notification");
        }

        if (!notification.isRead()) {
            notification.setRead(true);
            notification = notificationRepository.save(notification);
        }
        return toResponse(notification);
    }

    @Transactional
    public int markAllAsRead(UUID userId) {
        int updated = notificationRepository.markAllAsReadForUser(userId);
        log.debug("Marked {} notifications as read for user {}", updated, userId);
        return updated;
    }

    private NotificationResponse toResponse(UserNotification n) {
        return new NotificationResponse(
                n.getId(),
                n.getType(),
                n.getTitle(),
                n.getMessage(),
                n.getActionUrl(),
                n.getReferenceId(),
                n.isRead(),
                n.getCreatedAt()
        );
    }
}

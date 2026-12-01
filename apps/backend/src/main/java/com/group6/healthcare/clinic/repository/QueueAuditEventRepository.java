package com.group6.healthcare.clinic.repository;

import com.group6.healthcare.clinic.entity.QueueAuditEvent;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.*;

public interface QueueAuditEventRepository extends JpaRepository<QueueAuditEvent, UUID> {
    List<QueueAuditEvent> findByAppointmentIdOrderByCreatedAtDesc(UUID appointmentId);
}

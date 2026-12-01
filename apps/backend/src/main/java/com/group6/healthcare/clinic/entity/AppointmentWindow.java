package com.group6.healthcare.clinic.entity;

import jakarta.persistence.*;
import lombok.*;
import java.time.*;
import java.util.UUID;

@Entity @Table(name="appointment_windows") @Getter @Setter @NoArgsConstructor @AllArgsConstructor @Builder
public class AppointmentWindow {
    @Id @GeneratedValue(strategy=GenerationType.UUID) private UUID id;
    @Column(name="doctor_id", nullable=false) private UUID doctorId;
    @Column(name="window_date", nullable=false) private LocalDate windowDate;
    @Column(name="window_start", nullable=false) private OffsetDateTime windowStart;
    @Column(name="window_end", nullable=false) private OffsetDateTime windowEnd;
    @Column(nullable=false) private int capacity;
    @Column(name="booked_count", nullable=false) private int bookedCount;
    @Enumerated(EnumType.STRING) @Column(nullable=false) private AppointmentWindowStatus status;
    @Column(nullable=false) private String timezone;
    @Column(name="created_at", nullable=false, updatable=false) private OffsetDateTime createdAt;
    @Column(name="updated_at", nullable=false) private OffsetDateTime updatedAt;
    @PrePersist void create(){ if(createdAt==null) createdAt=OffsetDateTime.now(); updatedAt=createdAt; if(status==null)status=AppointmentWindowStatus.OPEN; if(timezone==null)timezone="UTC"; }
    @PreUpdate void update(){updatedAt=OffsetDateTime.now();}
}

package com.group6.healthcare.clinic.entity;
import jakarta.persistence.*; import lombok.*; import java.time.*; import java.util.UUID;
@Entity @Table(name="early_consultation_invitations") @Getter @Setter @NoArgsConstructor @AllArgsConstructor @Builder
public class EarlyConsultationInvitation {
 @Id @GeneratedValue(strategy=GenerationType.UUID) private UUID id;
 @Column(name="appointment_id",nullable=false) private UUID appointmentId; @Column(name="doctor_id",nullable=false) private UUID doctorId; @Column(name="patient_id",nullable=false) private UUID patientId;
 @Enumerated(EnumType.STRING) @Column(nullable=false) private EarlyInvitationStatus status;
 @Column(name="sent_at",nullable=false) private OffsetDateTime sentAt; @Column(name="expires_at",nullable=false) private OffsetDateTime expiresAt; private OffsetDateTime respondedAt;
 @Column(name="created_by_user_id",nullable=false) private UUID createdByUserId; private String responseReason; @Column(name="created_at",nullable=false) private OffsetDateTime createdAt; @Column(name="updated_at",nullable=false) private OffsetDateTime updatedAt;
 @PrePersist void create(){var n=OffsetDateTime.now(); if(sentAt==null)sentAt=n;if(createdAt==null)createdAt=n;updatedAt=n;if(status==null)status=EarlyInvitationStatus.PENDING;} @PreUpdate void update(){updatedAt=OffsetDateTime.now();}
}

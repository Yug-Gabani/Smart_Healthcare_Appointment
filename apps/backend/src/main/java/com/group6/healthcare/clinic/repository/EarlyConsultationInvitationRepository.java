package com.group6.healthcare.clinic.repository;

import com.group6.healthcare.clinic.entity.*;
import org.springframework.data.jpa.repository.*;
import org.springframework.data.repository.query.Param;
import java.time.*;
import java.util.*;
import jakarta.persistence.LockModeType;

public interface EarlyConsultationInvitationRepository extends JpaRepository<EarlyConsultationInvitation, UUID> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("select i from EarlyConsultationInvitation i where i.id=:id")
    Optional<EarlyConsultationInvitation> findForUpdate(@Param("id") UUID id);

    Optional<EarlyConsultationInvitation> findByAppointmentIdAndStatus(UUID appointmentId,
            EarlyInvitationStatus status);

    List<EarlyConsultationInvitation> findByStatusAndExpiresAtBefore(EarlyInvitationStatus status, OffsetDateTime now);

    List<EarlyConsultationInvitation> findByPatientIdAndStatusOrderBySentAtDesc(UUID patientId,
            EarlyInvitationStatus status);
}

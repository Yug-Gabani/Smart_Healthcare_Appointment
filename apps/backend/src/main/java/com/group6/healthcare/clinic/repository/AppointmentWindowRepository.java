package com.group6.healthcare.clinic.repository;

import com.group6.healthcare.clinic.entity.AppointmentWindow;
import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.*;
import org.springframework.data.repository.query.Param;
import java.time.*;
import java.util.*;

public interface AppointmentWindowRepository extends JpaRepository<AppointmentWindow, UUID> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("select w from AppointmentWindow w where w.id=:id")
    Optional<AppointmentWindow> findForUpdate(@Param("id") UUID id);

    List<AppointmentWindow> findByDoctorIdAndWindowStartBetweenOrderByWindowStart(UUID doctorId, OffsetDateTime from,
            OffsetDateTime to);

    Optional<AppointmentWindow> findByDoctorIdAndWindowStartAndWindowEnd(UUID doctorId, OffsetDateTime start,
            OffsetDateTime end);

    Optional<AppointmentWindow> findFirstByDoctorIdAndWindowStart(UUID doctorId, OffsetDateTime start);
}

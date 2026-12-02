package com.group6.healthcare.clinic.repository;

import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;
import com.group6.healthcare.clinic.entity.QueueStatus;
import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.Lock;

public interface AppointmentRepository extends JpaRepository<Appointment, UUID> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("select a from Appointment a where a.id = :id")
    java.util.Optional<Appointment> findForUpdate(@Param("id") UUID id);

    List<Appointment> findByDoctorIdAndQueueStatusInOrderByClinicalPriorityDescCheckedInAtAsc(UUID doctorId, List<com.group6.healthcare.clinic.entity.QueueStatus> statuses);

    @Query("select a from Appointment a where a.queueStatus = :status and a.checkInOpenAt <= :now")
    List<Appointment> findQueueStatusBefore(@Param("status") QueueStatus status, @Param("now") OffsetDateTime now);

    /**
     * Appointments that are still BOOKED or CONFIRMED but whose slot time has
     * already passed by at least the grace window. Used by the lifecycle
     * scheduler to auto-mark them EXPIRED without waiting for someone to open
     * the appointment in the UI.
     */
    @Query("SELECT a FROM Appointment a " +
           "JOIN DoctorSlot s ON s.id = a.slotId " +
           "WHERE a.status IN (com.group6.healthcare.clinic.entity.AppointmentStatus.BOOKED, " +
           "                  com.group6.healthcare.clinic.entity.AppointmentStatus.CONFIRMED) " +
           "  AND s.slotAt < :cutoff")
    List<Appointment> findLiveAppointmentsPastCutoff(@Param("cutoff") OffsetDateTime cutoff);

    /**
     * Live (BOOKED/CONFIRMED) appointments for this doctor whose slot sits in
     * the given window. Used to block a doctor from marking leave over
     * patients they haven't yet notified/cancelled.
     */
    @Query("SELECT a FROM Appointment a " +
           "JOIN DoctorSlot s ON s.id = a.slotId " +
           "WHERE a.doctorId = :doctorId " +
           "  AND a.status IN (com.group6.healthcare.clinic.entity.AppointmentStatus.BOOKED, " +
           "                  com.group6.healthcare.clinic.entity.AppointmentStatus.CONFIRMED) " +
           "  AND s.slotAt >= :from AND s.slotAt <= :to")
    List<Appointment> findLiveByDoctorAndSlotBetween(@Param("doctorId") UUID doctorId,
                                                     @Param("from") OffsetDateTime from,
                                                     @Param("to") OffsetDateTime to);

    List<Appointment> findByPatientIdOrderByCreatedAtDesc(UUID patientId);

    List<Appointment> findByDoctorIdAndStatusInOrderByCreatedAtDesc(UUID doctorId,
                                                                   List<AppointmentStatus> statuses);

    boolean existsByDoctorIdAndPatientId(UUID doctorId, UUID patientId);

    boolean existsBySlotId(UUID slotId);

    @Query("SELECT COUNT(a) > 0 FROM Appointment a " +
           "WHERE a.slotId = :slotId " +
           "  AND a.status IN (com.group6.healthcare.clinic.entity.AppointmentStatus.BOOKED, " +
           "                   com.group6.healthcare.clinic.entity.AppointmentStatus.CONFIRMED)")
    boolean existsLiveBySlotId(@Param("slotId") UUID slotId);

    long countByStatus(AppointmentStatus status);

    long countByDoctorId(UUID doctorId);

    long countByDoctorIdAndStatus(UUID doctorId, AppointmentStatus status);

    List<Appointment> findAllByOrderByCreatedAtDesc();

    Page<Appointment> findByCreatedAtBetween(OffsetDateTime from, OffsetDateTime to, Pageable pageable);

    Page<Appointment> findByCreatedAtBetweenAndStatus(OffsetDateTime from, OffsetDateTime to,
                                                      AppointmentStatus status, Pageable pageable);
}

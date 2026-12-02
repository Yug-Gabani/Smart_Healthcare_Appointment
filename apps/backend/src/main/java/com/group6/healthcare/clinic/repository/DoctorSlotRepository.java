package com.group6.healthcare.clinic.repository;

import com.group6.healthcare.clinic.entity.DoctorSlot;
import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Lock;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

public interface DoctorSlotRepository extends JpaRepository<DoctorSlot, UUID> {

    @Query("SELECT s FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.active = true AND s.booked = false AND s.slotAt >= :from " +
           "ORDER BY s.slotAt ASC")
    List<DoctorSlot> findOpenSlots(@Param("doctorId") UUID doctorId,
                                   @Param("from") OffsetDateTime from);

    @Query("SELECT s FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.active = true AND s.booked = false AND s.slotAt >= :from " +
           "ORDER BY s.slotAt ASC")
    List<DoctorSlot> findOpenSlotsLimited(@Param("doctorId") UUID doctorId,
                                          @Param("from") OffsetDateTime from,
                                          org.springframework.data.domain.Pageable pageable);

    @Query("SELECT s FROM DoctorSlot s WHERE s.doctorId = :doctorId AND s.active = true AND s.slotAt >= :from ORDER BY s.slotAt ASC")
    List<DoctorSlot> findSlotsLimited(@Param("doctorId") UUID doctorId,
                                      @Param("from") OffsetDateTime from,
                                      org.springframework.data.domain.Pageable pageable);

    @Query("SELECT s FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.active = true AND s.slotAt >= :from AND s.slotAt <= :to " +
           "ORDER BY s.slotAt ASC")
    List<DoctorSlot> findActiveSlotsBetween(@Param("doctorId") UUID doctorId,
                                            @Param("from") OffsetDateTime from,
                                            @Param("to") OffsetDateTime to);

    @Query("SELECT COUNT(s) FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.active = true AND s.booked = false AND s.slotAt >= :from AND s.slotAt <= :to")
    long countActiveOpenSlots(@Param("doctorId") UUID doctorId,
                              @Param("from") OffsetDateTime from,
                              @Param("to") OffsetDateTime to);

    @Query("SELECT MAX(s.slotAt) FROM DoctorSlot s WHERE s.doctorId = :doctorId AND s.active = true")
    Optional<OffsetDateTime> findLatestActiveSlotAt(@Param("doctorId") UUID doctorId);

    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("SELECT s FROM DoctorSlot s WHERE s.id = :id")
    Optional<DoctorSlot> findForUpdate(@Param("id") UUID id);

    boolean existsByDoctorIdAndSlotAt(UUID doctorId, OffsetDateTime slotAt);

    Optional<DoctorSlot> findByDoctorIdAndSlotAt(UUID doctorId, OffsetDateTime slotAt);

    @Modifying
    @Query("UPDATE DoctorSlot s SET s.active = false " +
           "WHERE s.doctorId = :doctorId AND s.slotAt > :from " +
           "  AND EXISTS (SELECT 1 FROM Appointment a WHERE a.slotId = s.id)")
    void deactivateReferencedFutureSlots(@Param("doctorId") UUID doctorId, @Param("from") OffsetDateTime from);

    @Modifying
    @Query("DELETE FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.booked = false AND s.slotAt > :from " +
           "  AND NOT EXISTS (SELECT 1 FROM Appointment a WHERE a.slotId = s.id)")
    void deleteUnbookedFutureSlots(@Param("doctorId") UUID doctorId, @Param("from") OffsetDateTime from);

    @Modifying
    @Query("UPDATE DoctorSlot s SET s.active = false " +
           "WHERE s.doctorId = :doctorId AND s.slotAt >= :from AND s.slotAt <= :to " +
           "  AND EXISTS (SELECT 1 FROM Appointment a WHERE a.slotId = s.id)")
    void deactivateReferencedSlotsBetween(@Param("doctorId") UUID doctorId, @Param("from") OffsetDateTime from, @Param("to") OffsetDateTime to);

    @Modifying
    @Query("DELETE FROM DoctorSlot s " +
           "WHERE s.doctorId = :doctorId AND s.booked = false AND s.slotAt >= :from AND s.slotAt <= :to " +
           "  AND NOT EXISTS (SELECT 1 FROM Appointment a WHERE a.slotId = s.id)")
    void deleteUnbookedSlotsBetween(@Param("doctorId") UUID doctorId, @Param("from") OffsetDateTime from, @Param("to") OffsetDateTime to);
}

package com.group6.healthcare.clinic;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.service.ConsultationService;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.ArgumentCaptor;
import org.mockito.ArgumentMatchers;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.data.redis.core.script.RedisScript;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Duration;
import java.util.Collections;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyDouble;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.lenient;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class ConsultationSignalingRedisTest {

    @Mock private ConsultationSessionRepository sessionRepository;
    @Mock private AppointmentRepository appointmentRepository;
    @Mock private DoctorRepository doctorRepository;
    @Mock private DoctorSlotRepository slotRepository;
    @Mock private UserRepository userRepository;
    @Mock private StringRedisTemplate redisTemplate;
    @Mock private ZSetOperations<String, String> zSetOps;

    private ConsultationService consultationService;
    private UUID appointmentId;
    private UUID patientId;
    private UUID doctorUserId;

    @BeforeEach
    void setUp() {
        consultationService = new ConsultationService(
                sessionRepository,
                appointmentRepository,
                doctorRepository,
                slotRepository,
                userRepository
        );
        ReflectionTestUtils.setField(consultationService, "redisTemplate", redisTemplate);

        appointmentId = UUID.randomUUID();
        patientId = UUID.randomUUID();
        doctorUserId = UUID.randomUUID();
        UUID doctorId = UUID.randomUUID();

        Doctor doctor = Doctor.builder()
                .id(doctorId)
                .userId(doctorUserId)
                .fullName("Dr. Signal Clinician")
                .specialty("Cardiology")
                .hospital("PulseCare Clinic")
                .build();

        Appointment appt = Appointment.builder()
                .id(appointmentId)
                .patientId(patientId)
                .doctorId(doctorId)
                .slotId(UUID.randomUUID())
                .consultationType(ConsultationType.VIDEO)
                .urgency(Urgency.ROUTINE)
                .status(AppointmentStatus.CONFIRMED)
                .build();

        lenient().when(appointmentRepository.findById(appointmentId)).thenReturn(Optional.of(appt));
        lenient().when(doctorRepository.findById(doctorId)).thenReturn(Optional.of(doctor));
    }

    @Test
    @DisplayName("pushSignal and pollSignals use Redis sorted sets with monotonic timestamp and TTL when Redis is online")
    void testRedisZSetSignalingAndExpiry() throws Exception {
        long issuedTs = 1_750_000_000_123L;
        String signalKey = "consultation:signals:" + appointmentId;
        String tsKey = "consultation:signals:ts:" + appointmentId;

        when(redisTemplate.opsForZSet()).thenReturn(zSetOps);
        when(redisTemplate.execute(
                ArgumentMatchers.<RedisScript<Long>>any(),
                eq(Collections.singletonList(tsKey)),
                any(),
                any()
        )).thenReturn(issuedTs);

        ConsultationSignalMessage offer = new ConsultationSignalMessage(
                "SDP_OFFER",
                doctorUserId,
                "DOCTOR",
                "{\"sdp\":{\"type\":\"offer\"}}",
                0L
        );

        consultationService.pushSignal(appointmentId, offer);

        ArgumentCaptor<String> jsonCaptor = ArgumentCaptor.forClass(String.class);
        verify(zSetOps).removeRangeByScore(eq(signalKey), eq(Double.NEGATIVE_INFINITY), eq((double) (issuedTs - 120_000L - 1L)));
        verify(zSetOps).add(eq(signalKey), jsonCaptor.capture(), eq((double) issuedTs));
        verify(redisTemplate).expire(eq(signalKey), eq(Duration.ofSeconds(180)));

        String storedJson = jsonCaptor.getValue();
        ConsultationSignalMessage deserialized = new ObjectMapper().readValue(storedJson, ConsultationSignalMessage.class);
        assertThat(deserialized.type()).isEqualTo("SDP_OFFER");
        assertThat(deserialized.senderId()).isEqualTo(doctorUserId);
        assertThat(deserialized.senderRole()).isEqualTo("DOCTOR");
        assertThat(deserialized.timestamp()).isEqualTo(issuedTs);

        // Local map remains empty because Redis handled the write
        Map<?, ?> localQueues = (Map<?, ?>) ReflectionTestUtils.getField(consultationService, "signalQueues");
        assertThat(localQueues).isEmpty();

        // Patient polling receives the Redis message; doctor polling filters out their own message
        Set<String> storedSet = new LinkedHashSet<>();
        storedSet.add(storedJson);
        when(zSetOps.rangeByScore(eq(signalKey), anyDouble(), eq(Double.POSITIVE_INFINITY))).thenReturn(storedSet);

        List<ConsultationSignalMessage> patientSignals = consultationService.pollSignals(appointmentId, patientId, issuedTs - 500L);
        assertThat(patientSignals).hasSize(1);
        assertThat(patientSignals.get(0).type()).isEqualTo("SDP_OFFER");

        List<ConsultationSignalMessage> doctorSignals = consultationService.pollSignals(appointmentId, doctorUserId, issuedTs - 500L);
        assertThat(doctorSignals).isEmpty();
    }

    @Test
    @DisplayName("Redis unavailability falls back to local queue and evicts empty/expired rooms cleanly")
    @SuppressWarnings("unchecked")
    void testRedisFallbackAndLocalRoomEviction() {
        when(redisTemplate.execute(
                ArgumentMatchers.<RedisScript<Long>>any(),
                ArgumentMatchers.<List<String>>any(),
                any(),
                any()
        )).thenThrow(new RuntimeException("Redis offline"));
        when(redisTemplate.opsForZSet()).thenThrow(new RuntimeException("Redis offline"));

        ConsultationSignalMessage readySignal = new ConsultationSignalMessage(
                "PEER_READY",
                patientId,
                "PATIENT",
                "{\"role\":\"PATIENT\"}",
                0L
        );

        consultationService.pushSignal(appointmentId, readySignal);

        List<ConsultationSignalMessage> polled = consultationService.pollSignals(appointmentId, doctorUserId, 0L);
        assertThat(polled).hasSize(1);
        assertThat(polled.get(0).type()).isEqualTo("PEER_READY");

        Map<UUID, List<ConsultationSignalMessage>> localQueues =
                (Map<UUID, List<ConsultationSignalMessage>>) ReflectionTestUtils.getField(consultationService, "signalQueues");
        assertThat(localQueues).containsKey(appointmentId);

        // Seed an unrelated abandoned room with an expired signal (> 2 minutes old)
        UUID staleRoomId = UUID.randomUUID();
        localQueues.put(staleRoomId, new java.util.ArrayList<>(List.of(
                new ConsultationSignalMessage(
                        "CHAT",
                        patientId,
                        "PATIENT",
                        "abandoned",
                        System.currentTimeMillis() - 300_000L
                )
        )));

        // Pushing to the active room sweeps and evicts the stale abandoned room key
        consultationService.pushSignal(appointmentId, readySignal);
        assertThat(localQueues).doesNotContainKey(staleRoomId);

        // Replace active entry with an expired timestamp and verify pollSignals evicts its key too
        localQueues.get(appointmentId).clear();
        localQueues.get(appointmentId).add(new ConsultationSignalMessage(
                "CHAT",
                patientId,
                "PATIENT",
                "stale",
                System.currentTimeMillis() - 300_000L
        ));

        List<ConsultationSignalMessage> afterExpiry = consultationService.pollSignals(appointmentId, doctorUserId, 0L);
        assertThat(afterExpiry).isEmpty();
        assertThat(localQueues).doesNotContainKey(appointmentId);
    }
}

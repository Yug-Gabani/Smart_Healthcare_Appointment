package com.group6.healthcare.clinic.service;

import com.group6.healthcare.clinic.dto.SlotHoldResponse;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Duration;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class RedisSlotReservationServiceUnitTest {

    @Test
    void localFallbackAndRedisSuccessAndCollisionPaths() {
        RedisSlotReservationService local = new RedisSlotReservationService();
        UUID slotId = UUID.randomUUID();
        UUID p1 = UUID.randomUUID();
        UUID p2 = UUID.randomUUID();

        assertThat(local.acquireHold(null, p1, 60L).success()).isFalse();
        assertThat(local.isSlotAvailableForPatient(null, p1)).isFalse();
        assertThat(local.getHoldMetadata(null, p1).onHold()).isFalse();
        assertThat(local.purgeAnyHold(null)).isFalse();
        assertThat(local.releaseHold(null, p1)).isFalse();

        assertThat(local.acquireHold(slotId, p1, 0L).success()).isTrue(); // default 600s
        assertThat(local.acquireHold(slotId, p1, 300L).success()).isTrue(); // refresh same patient
        assertThat(local.acquireHold(slotId, p2, 300L).success()).isFalse(); // collision
        assertThat(local.isSlotAvailableForPatient(slotId, p1)).isTrue();
        assertThat(local.isSlotAvailableForPatient(slotId, p2)).isFalse();
        assertThat(local.getHoldMetadata(slotId, p1).heldByYou()).isTrue();
        assertThat(local.releaseHold(slotId, p2)).isFalse();
        assertThat(local.releaseHold(slotId, p1)).isTrue();
        assertThat(local.isSlotAvailableForPatient(slotId, p2)).isTrue();
        local.acquireHold(slotId, p2, 60L);
        assertThat(local.purgeAnyHold(slotId)).isTrue();

        // Mocked Redis path
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        @SuppressWarnings("unchecked")
        ValueOperations<String, String> ops = mock(ValueOperations.class);
        when(redis.opsForValue()).thenReturn(ops);
        ReflectionTestUtils.setField(local, "redisTemplate", redis);

        String key = "slot:hold:" + slotId;
        when(ops.setIfAbsent(eq(key), eq(p1.toString()), any(Duration.class))).thenReturn(true);
        SlotHoldResponse acquired = local.acquireHold(slotId, p1, 120L);
        assertThat(acquired.success()).isTrue();

        when(ops.setIfAbsent(eq(key), eq(p1.toString()), any(Duration.class))).thenReturn(false);
        when(ops.get(key)).thenReturn(p1.toString());
        assertThat(local.acquireHold(slotId, p1, 120L).success()).isTrue();
        assertThat(local.isSlotAvailableForPatient(slotId, p1)).isTrue();
        assertThat(local.getHoldMetadata(slotId, p1).heldByYou()).isTrue();

        when(ops.setIfAbsent(eq(key), eq(p2.toString()), any(Duration.class))).thenReturn(false);
        when(redis.getExpire(key)).thenReturn(95L);
        assertThat(local.acquireHold(slotId, p2, 120L).success()).isFalse();
        assertThat(local.isSlotAvailableForPatient(slotId, p2)).isFalse();

        when(redis.delete(key)).thenReturn(true);
        assertThat(local.purgeAnyHold(slotId)).isTrue();
        when(redis.execute(any(), anyList(), any())).thenReturn(1L);
        assertThat(local.releaseHold(slotId, p1)).isTrue();
    }
}

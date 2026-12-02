package com.group6.healthcare.payment.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.payment.entity.PaymentOutbox;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import org.apache.kafka.clients.producer.ProducerRecord;
import org.apache.kafka.clients.producer.RecordMetadata;
import org.apache.kafka.common.TopicPartition;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Instant;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class OutboxPublisherServiceTest {

    private PaymentOutboxRepository outboxRepo;
    private ObjectMapper om;
    private NotificationAuditService audit;
    private PaymentReceiptEmailService emailSvc;
    private OutboxPublisherService service;

    @BeforeEach
    void setUp() {
        outboxRepo = mock(PaymentOutboxRepository.class);
        om = new ObjectMapper().findAndRegisterModules();
        audit = mock(NotificationAuditService.class);
        emailSvc = mock(PaymentReceiptEmailService.class);
        service = new OutboxPublisherService(outboxRepo, om, audit);
        ReflectionTestUtils.setField(service, "emailService", emailSvc);
        when(outboxRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
    }

    @Test
    void handlesEmptyExhaustedRetriesDirectFallbackKafkaSuccessFailureAndBadJson() throws Exception {
        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of());
        service.pollAndPublish();

        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "a@b.com", "Pat", "Doc", 50000L, "INR", "pay_1", "order_1", Instant.now(), "+919876543210", "10:00");
        String json = om.writeValueAsString(evt);

        PaymentOutbox exhausted = PaymentOutbox.builder().id(UUID.randomUUID()).retryCount(5).status(PaymentOutbox.Status.FAILED).build();
        PaymentOutbox direct = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("order_1").payload(json).status(PaymentOutbox.Status.PENDING).build();
        PaymentOutbox badJson = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("order_bad").payload("{broken").status(PaymentOutbox.Status.PENDING).build();

        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(exhausted, direct, badJson));
        service.publishPending();

        assertThat(direct.getStatus()).isEqualTo(PaymentOutbox.Status.SENT);
        assertThat(badJson.getStatus()).isEqualTo(PaymentOutbox.Status.FAILED);
        verify(emailSvc).onPaymentSuccess(evt);

        // Kafka success & failure callbacks
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafka = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(service, "kafkaTemplate", kafka);

        PaymentOutbox kafkaOk = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("order_ok").payload(json).status(PaymentOutbox.Status.PENDING).build();
        PaymentOutbox kafkaFail = PaymentOutbox.builder().id(UUID.randomUUID()).aggregateId("order_fail").payload(json).status(PaymentOutbox.Status.PENDING).build();

        RecordMetadata meta = new RecordMetadata(new TopicPartition("payment-receipt-topic", 1), 0, 42, 0L, 0, 0);
        SendResult<String, PaymentSuccessEvent> sr = new SendResult<>(new ProducerRecord<>("payment-receipt-topic", "order_ok", evt), meta);

        when(kafka.send(any(), any(), any()))
                .thenReturn(CompletableFuture.completedFuture(sr))
                .thenReturn(CompletableFuture.failedFuture(new RuntimeException("broker down")));

        when(outboxRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(kafkaOk, kafkaFail));
        service.publishPending();

        assertThat(kafkaOk.getStatus()).isEqualTo(PaymentOutbox.Status.SENT);
        assertThat(kafkaFail.getStatus()).isEqualTo(PaymentOutbox.Status.FAILED);
        assertThat(kafkaFail.getRetryCount()).isEqualTo(1);
    }
}

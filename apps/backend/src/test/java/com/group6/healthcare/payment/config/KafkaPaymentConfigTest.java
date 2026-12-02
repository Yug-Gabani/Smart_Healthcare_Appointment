package com.group6.healthcare.payment.config;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.entity.PaymentOutbox;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentOutboxRepository;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.OutboxPublisherService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.user.repository.UserRepository;
import org.apache.kafka.clients.CommonClientConfigs;
import org.apache.kafka.clients.admin.NewTopic;
import org.apache.kafka.clients.producer.ProducerConfig;
import org.apache.kafka.common.config.SaslConfigs;
import org.apache.kafka.common.config.SslConfigs;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.boot.autoconfigure.kafka.DefaultKafkaConsumerFactoryCustomizer;
import org.springframework.boot.autoconfigure.kafka.KafkaProperties;
import org.springframework.boot.ssl.SslBundles;
import org.springframework.kafka.core.DefaultKafkaConsumerFactory;
import org.springframework.kafka.core.KafkaAdmin;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.core.ProducerFactory;
import org.springframework.test.util.ReflectionTestUtils;

import java.time.Instant;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class KafkaPaymentConfigTest {

    @Test
    void buildsEmptySecurityWhenUnconfiguredAndSafeDefaults() {
        KafkaPaymentConfig cfg = new KafkaPaymentConfig();
        assertThat(cfg.buildSecurityProperties()).isEmpty();

        ReflectionTestUtils.setField(cfg, "bootstrapServers", " ");
        ReflectionTestUtils.setField(cfg, "maxBlockMs", "");
        ReflectionTestUtils.setField(cfg, "compressionType", " ");
        KafkaAdmin admin = cfg.kafkaAdmin();
        assertThat(admin.getConfigurationProperties().get(ProducerConfig.BOOTSTRAP_SERVERS_CONFIG))
                .isEqualTo("localhost:9092");

        ProducerFactory<String, PaymentSuccessEvent> pf = cfg.producerFactory();
        assertThat(pf.getConfigurationProperties().get(ProducerConfig.MAX_BLOCK_MS_CONFIG)).isEqualTo("10000");
        assertThat(pf.getConfigurationProperties().get(ProducerConfig.COMPRESSION_TYPE_CONFIG)).isEqualTo("snappy");

        NewTopic topic = cfg.paymentReceiptTopic();
        NewTopic dlq = cfg.paymentReceiptDlqTopic();
        assertThat(topic.numPartitions()).isEqualTo(2);
        assertThat(topic.replicationFactor()).isEqualTo((short) 1);
        assertThat(dlq.name()).isEqualTo(KafkaPaymentConfig.PAYMENT_RECEIPT_DLQ_TOPIC);

        DefaultKafkaConsumerFactory<Object, Object> cf = new DefaultKafkaConsumerFactory<>(new HashMap<>());
        DefaultKafkaConsumerFactoryCustomizer customizer = cfg.aivenConsumerSecurityCustomizer();
        customizer.customize(cf);
        assertThat(cf.getConfigurationProperties()).isEmpty();
    }

    @Test
    void configuresAivenSaslSslWithPemCaCertAndConsumerCustomizer() {
        KafkaPaymentConfig cfg = new KafkaPaymentConfig();
        KafkaProperties kafkaProperties = new KafkaProperties();
        kafkaProperties.setBootstrapServers(List.of());
        @SuppressWarnings("unchecked")
        ObjectProvider<SslBundles> bundlesProvider = mock(ObjectProvider.class);
        when(bundlesProvider.getIfAvailable()).thenReturn(null);

        ReflectionTestUtils.setField(cfg, "kafkaProperties", kafkaProperties);
        ReflectionTestUtils.setField(cfg, "sslBundlesProvider", bundlesProvider);
        ReflectionTestUtils.setField(cfg, "bootstrapServers", "kafka-demo-proj.aivencloud.com:21456");
        ReflectionTestUtils.setField(cfg, "saslMechanism", "SCRAM-SHA-256");
        ReflectionTestUtils.setField(cfg, "saslUsername", "avnadmin");
        ReflectionTestUtils.setField(cfg, "saslPassword", "p@ss\"\\123");
        ReflectionTestUtils.setField(cfg, "sslCaCert", "\"-----BEGIN CERTIFICATE-----\\nABC\\n-----END CERTIFICATE-----\"");
        ReflectionTestUtils.setField(cfg, "compressionType", "gzip");

        Map<String, Object> sec = cfg.buildSecurityProperties();
        assertThat(sec.get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SASL_SSL");
        assertThat(sec.get(SaslConfigs.SASL_MECHANISM)).isEqualTo("SCRAM-SHA-256");
        assertThat((String) sec.get(SaslConfigs.SASL_JAAS_CONFIG))
                .contains("ScramLoginModule")
                .contains("username=\"avnadmin\"")
                .contains("password=\"p@ss\\\"\\\\123\"");
        assertThat(sec.get(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG)).isEqualTo("PEM");
        assertThat(sec.get(SslConfigs.SSL_TRUSTSTORE_CERTIFICATES_CONFIG))
                .isEqualTo("-----BEGIN CERTIFICATE-----\nABC\n-----END CERTIFICATE-----");
        assertThat(sec.get(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG)).isEqualTo("https");

        KafkaAdmin admin = cfg.kafkaAdmin();
        assertThat(admin.getConfigurationProperties().get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG))
                .isEqualTo("SASL_SSL");

        ProducerFactory<String, PaymentSuccessEvent> pf = cfg.producerFactory();
        assertThat(pf.getConfigurationProperties().get(ProducerConfig.COMPRESSION_TYPE_CONFIG)).isEqualTo("gzip");

        DefaultKafkaConsumerFactory<Object, Object> cf = new DefaultKafkaConsumerFactory<>(new HashMap<>());
        cfg.aivenConsumerSecurityCustomizer().customize(cf);
        assertThat(cf.getConfigurationProperties().get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG))
                .isEqualTo("SASL_SSL");
    }

    @Test
    void configuresMtlsSslPlainSaslAndFileBackedStores() {
        // 1. Inline PEM mTLS (auto-detected as SSL)
        KafkaPaymentConfig mtls = new KafkaPaymentConfig();
        ReflectionTestUtils.setField(mtls, "bootstrapServers", "kafka-mtls.aivencloud.com:21456");
        ReflectionTestUtils.setField(mtls, "sslCaCert", "'-----BEGIN CERTIFICATE-----\\r\\nCA\\r\\n-----END CERTIFICATE-----'");
        ReflectionTestUtils.setField(mtls, "sslClientCert", "-----BEGIN CERTIFICATE-----\nCERT\n-----END CERTIFICATE-----");
        ReflectionTestUtils.setField(mtls, "sslClientKey", "-----BEGIN PRIVATE KEY-----\nKEY\n-----END PRIVATE KEY-----");
        ReflectionTestUtils.setField(mtls, "sslKeyPassword", "keypass");
        ReflectionTestUtils.setField(mtls, "sslEndpointIdentificationAlgorithm", "none");

        Map<String, Object> mtlsProps = mtls.buildSecurityProperties();
        assertThat(mtlsProps.get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SSL");
        assertThat(mtlsProps.get(SslConfigs.SSL_KEYSTORE_TYPE_CONFIG)).isEqualTo("PEM");
        assertThat(mtlsProps.get(SslConfigs.SSL_KEY_PASSWORD_CONFIG)).isEqualTo("keypass");
        assertThat(mtlsProps.get(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG)).isEqualTo("");

        // 2. Explicit SASL_PLAINTEXT + PLAIN + explicit JAAS override
        KafkaPaymentConfig plainSasl = new KafkaPaymentConfig();
        ReflectionTestUtils.setField(plainSasl, "saslMechanism", "PLAIN");
        ReflectionTestUtils.setField(plainSasl, "saslUsername", "user1");
        ReflectionTestUtils.setField(plainSasl, "saslPassword", "secret1");
        Map<String, Object> plainProps = plainSasl.buildSecurityProperties();
        assertThat(plainProps.get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SASL_PLAINTEXT");
        assertThat((String) plainProps.get(SaslConfigs.SASL_JAAS_CONFIG)).contains("PlainLoginModule");

        ReflectionTestUtils.setField(plainSasl, "saslJaasConfig", "custom.LoginModule required;");
        ReflectionTestUtils.setField(plainSasl, "securityProtocol", "sasl_ssl");
        ReflectionTestUtils.setField(plainSasl, "sslTruststoreLocation", "/etc/secrets/truststore.jks");
        ReflectionTestUtils.setField(plainSasl, "sslTruststoreType", "JKS");
        ReflectionTestUtils.setField(plainSasl, "sslTruststorePassword", "tpass");
        ReflectionTestUtils.setField(plainSasl, "sslKeystoreLocation", "/etc/secrets/keystore.p12");
        ReflectionTestUtils.setField(plainSasl, "sslKeystoreType", "PKCS12");
        ReflectionTestUtils.setField(plainSasl, "sslKeystorePassword", "kpass");
        ReflectionTestUtils.setField(plainSasl, "sslKeyPassword", "keyp");
        ReflectionTestUtils.setField(plainSasl, "sslEndpointIdentificationAlgorithm", "");

        Map<String, Object> fileProps = plainSasl.buildSecurityProperties();
        assertThat(fileProps.get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SASL_SSL");
        assertThat(fileProps.get(SaslConfigs.SASL_JAAS_CONFIG)).isEqualTo("custom.LoginModule required;");
        assertThat(fileProps.get(SslConfigs.SSL_TRUSTSTORE_LOCATION_CONFIG)).isEqualTo("/etc/secrets/truststore.jks");
        assertThat(fileProps.get(SslConfigs.SSL_KEYSTORE_LOCATION_CONFIG)).isEqualTo("/etc/secrets/keystore.p12");
        assertThat(fileProps.get(SslConfigs.SSL_KEY_PASSWORD_CONFIG)).isEqualTo("keyp");
        assertThat(fileProps).doesNotContainKey(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG);

        // 3. Additional edge combinations for full branch coverage
        KafkaPaymentConfig edge = new KafkaPaymentConfig();
        KafkaProperties propsWithServers = new KafkaProperties();
        propsWithServers.setBootstrapServers(List.of("b1:9092"));
        ReflectionTestUtils.setField(edge, "kafkaProperties", propsWithServers);
        ReflectionTestUtils.setField(edge, "bootstrapServers", null);
        ReflectionTestUtils.setField(edge, "maxBlockMs", null);
        assertThat(edge.kafkaAdmin().getConfigurationProperties().get(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG))
                .isEqualTo(List.of("b1:9092"));

        // Non-empty string bootstrap server in config map
        Map<String, Object> strBootMap = new HashMap<>();
        strBootMap.put(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG, "   ");
        ReflectionTestUtils.invokeMethod(edge, "applyBootstrapServers", strBootMap, CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG);
        assertThat(strBootMap.get(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG)).isEqualTo("localhost:9092");
        strBootMap.put(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG, "explicit:9092");
        ReflectionTestUtils.invokeMethod(edge, "applyBootstrapServers", strBootMap, CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG);
        assertThat(strBootMap.get(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG)).isEqualTo("explicit:9092");
        strBootMap.put(CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG, Integer.valueOf(1));
        ReflectionTestUtils.invokeMethod(edge, "applyBootstrapServers", strBootMap, CommonClientConfigs.BOOTSTRAP_SERVERS_CONFIG);

        // Auto-detect via saslJaasConfig + aivencloud host, missing user/pass, missing optional truststore/keystore attrs
        ReflectionTestUtils.setField(edge, "bootstrapServers", "svc.aivencloud.com:9092");
        ReflectionTestUtils.setField(edge, "saslJaasConfig", "jaas");
        assertThat(edge.buildSecurityProperties().get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SASL_SSL");

        ReflectionTestUtils.setField(edge, "saslJaasConfig", "");
        ReflectionTestUtils.setField(edge, "saslUsername", "onlyUser");
        ReflectionTestUtils.setField(edge, "saslPassword", "");
        ReflectionTestUtils.setField(edge, "sslTruststoreLocation", "/ca.pem");
        assertThat(edge.buildSecurityProperties().get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SSL");

        ReflectionTestUtils.setField(edge, "saslUsername", "");
        ReflectionTestUtils.setField(edge, "sslTruststoreLocation", "");
        ReflectionTestUtils.setField(edge, "sslClientCert", "certOnly");
        assertThat(edge.buildSecurityProperties()).isEmpty();

        ReflectionTestUtils.setField(edge, "sslKeystoreLocation", "/ks.p12");
        assertThat(edge.buildSecurityProperties().get(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG)).isEqualTo("SSL");

        ReflectionTestUtils.setField(edge, "securityProtocol", "SASL_SSL");
        ReflectionTestUtils.setField(edge, "saslMechanism", "");
        ReflectionTestUtils.setField(edge, "sslKeystoreLocation", "");
        ReflectionTestUtils.setField(edge, "sslClientCert", "C");
        ReflectionTestUtils.setField(edge, "sslClientKey", "K");
        Map<String, Object> edgeNoKeyPass = edge.buildSecurityProperties();
        assertThat(edgeNoKeyPass.get(SaslConfigs.SASL_MECHANISM)).isEqualTo("SCRAM-SHA-256");
        assertThat(edgeNoKeyPass).doesNotContainKey(SslConfigs.SSL_KEY_PASSWORD_CONFIG);
        assertThat(edgeNoKeyPass).doesNotContainKey(SaslConfigs.SASL_JAAS_CONFIG);

        ReflectionTestUtils.setField(edge, "saslUsername", "u");
        ReflectionTestUtils.setField(edge, "saslPassword", "");
        assertThat(edge.buildSecurityProperties()).doesNotContainKey(SaslConfigs.SASL_JAAS_CONFIG);

        // normalizePem quote edge cases
        assertThat(KafkaPaymentConfig.normalizePem("x")).isEqualTo("x");
        assertThat(KafkaPaymentConfig.normalizePem("\"unclosed")).isEqualTo("\"unclosed");
        assertThat(KafkaPaymentConfig.normalizePem("'unclosed")).isEqualTo("'unclosed");
        assertThat(KafkaPaymentConfig.normalizePem("\"closed'")).isEqualTo("\"closed'");
    }

    @Test
    void respectsKafkaEnabledFlagInOutboxPublisherPaymentServiceAndTestbench() throws Exception {
        PaymentOutboxRepository outRepo = mock(PaymentOutboxRepository.class);
        when(outRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        ObjectMapper om = new ObjectMapper().findAndRegisterModules();
        NotificationAuditService audit = mock(NotificationAuditService.class);
        PaymentReceiptEmailService emailSvc = mock(PaymentReceiptEmailService.class);

        OutboxPublisherService ops = new OutboxPublisherService(outRepo, om, audit);
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> kafkaMock = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(ops, "kafkaTemplate", kafkaMock);
        ReflectionTestUtils.setField(ops, "emailService", emailSvc);
        ReflectionTestUtils.setField(ops, "kafkaEnabled", false);

        PaymentSuccessEvent evt = new PaymentSuccessEvent(
                UUID.randomUUID(), "p@e.com", "Pat", "Dr", 50000L, "INR", "pay_1", "ord_disabled", Instant.now(), "+91", "10:00");
        PaymentOutbox rec = PaymentOutbox.builder()
                .id(UUID.randomUUID()).aggregateId("ord_disabled").payload(om.writeValueAsString(evt))
                .status(PaymentOutbox.Status.PENDING).build();
        when(outRepo.findTop50ByStatusInOrderByCreatedAtAsc(any())).thenReturn(List.of(rec));

        ops.publishPending();
        verify(kafkaMock, never()).send(any(), any(), any());
        verify(emailSvc).onPaymentSuccess(evt);

        // PaymentService fallback branch when kafkaEnabled=false
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentService paySvc = new PaymentService(
                poRepo, mock(UserRepository.class), mock(DoctorRepository.class),
                mock(PdfReceiptGeneratorService.class), emailSvc);
        ReflectionTestUtils.setField(paySvc, "kafkaTemplate", kafkaMock);
        ReflectionTestUtils.setField(paySvc, "kafkaEnabled", false);
        PaymentOrder order = PaymentOrder.builder()
                .id(UUID.randomUUID()).razorpayOrderId("order_sim_d").razorpayPaymentId("pay_d")
                .amountPaise(1000L).currency("INR").status(PaymentOrder.Status.PAID).build();
        ReflectionTestUtils.invokeMethod(paySvc, "publishPaymentSuccess", order);
        verify(kafkaMock, never()).send(any(), any(), any());

        // PaymentTestbenchController enabled vs disabled reporting
        PaymentService mockPaySvc = mock(PaymentService.class);
        when(mockPaySvc.createOrder(any(), any())).thenReturn(new com.group6.healthcare.payment.dto.CreatePaymentOrderResponse(
                UUID.randomUUID(), "order_tb_on", 50000L, "INR", "rzp", "rcpt", "CREATED"));
        when(mockPaySvc.getRazorpayKeySecret()).thenReturn("sec");
        when(mockPaySvc.computeHmacSha256(any(), any())).thenReturn("sig");
        when(mockPaySvc.verifyPayment(any())).thenReturn(new com.group6.healthcare.payment.dto.VerifyPaymentResponse(
                "PAID", "order_tb_on", "pay_on", UUID.randomUUID()));
        when(mockPaySvc.getReceiptPdf("order_tb_on")).thenReturn(new byte[] {1});

        PaymentTestbenchController tb = new PaymentTestbenchController(
                mockPaySvc, poRepo, mock(UserRepository.class), mock(DoctorRepository.class),
                mock(AppointmentRepository.class), mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaEnabled", true);
        ReflectionTestUtils.setField(tb, "kafkaSecurityProtocol", "SASL_SSL");
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "kafka-demo.aivencloud.com:21456");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp.gmail.com");
        ReflectionTestUtils.setField(tb, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "123");
        ReflectionTestUtils.setField(tb, "twilioFrom", "+1415");

        var simResp = tb.simulatePayment(null).getBody().data();
        assertThat(simResp.kafkaEventStatus()).contains("DISPATCHED TO KAFKA");

        @SuppressWarnings("unchecked")
        Map<String, Object> kafkaDiag = (Map<String, Object>) tb.checkAllApis().getBody().data().get("kafkaEventStreaming");
        assertThat(kafkaDiag.get("enabled")).isEqualTo(true);
        assertThat(kafkaDiag.get("provider")).isEqualTo("Aiven Apache Kafka");
        assertThat(kafkaDiag.get("securityProtocol")).isEqualTo("SASL_SSL");

        ReflectionTestUtils.setField(tb, "kafkaSecurityProtocol", null);
        @SuppressWarnings("unchecked")
        Map<String, Object> kafkaDiagAuto = (Map<String, Object>) tb.checkAllApis().getBody().data().get("kafkaEventStreaming");
        assertThat(kafkaDiagAuto.get("securityProtocol")).isEqualTo("AUTO (SSL/SASL_SSL)");

        ReflectionTestUtils.setField(tb, "kafkaSecurityProtocol", " ");
        ReflectionTestUtils.setField(tb, "mailPassword", "app-pass");
        @SuppressWarnings("unchecked")
        Map<String, Object> kafkaDiagBlank = (Map<String, Object>) tb.checkAllApis().getBody().data().get("kafkaEventStreaming");
        assertThat(kafkaDiagBlank.get("securityProtocol")).isEqualTo("AUTO (SSL/SASL_SSL)");

        ReflectionTestUtils.setField(tb, "mailUsername", " ");
        assertThat(((Map<?, ?>) tb.checkAllApis().getBody().data().get("gmailSmtpMailer")).get("configured")).isEqualTo(false);
        ReflectionTestUtils.setField(tb, "mailUsername", null);
        assertThat(((Map<?, ?>) tb.checkAllApis().getBody().data().get("gmailSmtpMailer")).get("configured")).isEqualTo(false);
        ReflectionTestUtils.setField(tb, "mailUsername", "u@e.com");
        ReflectionTestUtils.setField(tb, "mailPassword", null);
        assertThat(((Map<?, ?>) tb.checkAllApis().getBody().data().get("gmailSmtpMailer")).get("configured")).isEqualTo(false);
    }
}

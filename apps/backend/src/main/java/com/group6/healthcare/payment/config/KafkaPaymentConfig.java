package com.group6.healthcare.payment.config;

import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import org.apache.kafka.clients.CommonClientConfigs;
import org.apache.kafka.clients.admin.AdminClientConfig;
import org.apache.kafka.clients.admin.NewTopic;
import org.apache.kafka.clients.producer.ProducerConfig;
import org.apache.kafka.common.TopicPartition;
import org.apache.kafka.common.config.SaslConfigs;
import org.apache.kafka.common.config.SslConfigs;
import org.apache.kafka.common.serialization.StringSerializer;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.boot.autoconfigure.kafka.DefaultKafkaConsumerFactoryCustomizer;
import org.springframework.boot.autoconfigure.kafka.KafkaProperties;
import org.springframework.boot.ssl.SslBundles;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.config.TopicBuilder;
import org.springframework.kafka.core.DefaultKafkaProducerFactory;
import org.springframework.kafka.core.KafkaAdmin;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.core.ProducerFactory;
import org.springframework.kafka.listener.DeadLetterPublishingRecoverer;
import org.springframework.kafka.listener.DefaultErrorHandler;
import org.springframework.kafka.support.ExponentialBackOffWithMaxRetries;
import org.springframework.kafka.support.serializer.JsonSerializer;

import java.util.Collection;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

/**
 * Kafka configuration supporting managed Aiven for Apache Kafka clusters
 * (SASL_SSL SCRAM-SHA-256/512 and mTLS SSL with inline PEM or file-backed keystores/truststores)
 * as well as graceful fallback when Kafka is disabled.
 */
@Configuration
public class KafkaPaymentConfig {

    public static final String PAYMENT_RECEIPT_TOPIC = "payment-receipt-topic";
    public static final String PAYMENT_RECEIPT_DLQ_TOPIC = "payment-receipt-dlq";

    @Autowired(required = false)
    private KafkaProperties kafkaProperties;

    @Autowired(required = false)
    private ObjectProvider<SslBundles> sslBundlesProvider;

    @Value("${spring.kafka.bootstrap-servers:localhost:9092}")
    private String bootstrapServers = "localhost:9092";

    @Value("${spring.kafka.producer.properties.max.block.ms:10000}")
    private String maxBlockMs = "10000";

    @Value("${spring.kafka.topic.auto-create:false}")
    private boolean autoCreateTopics = false;

    @Value("${app.kafka.topic.partitions:2}")
    private int topicPartitions = 2;

    @Value("${app.kafka.topic.replicas:1}")
    private int topicReplicas = 1;

    @Value("${app.kafka.producer.compression-type:snappy}")
    private String compressionType = "snappy";

    @Value("${app.kafka.security-protocol:}")
    private String securityProtocol = "";

    @Value("${app.kafka.sasl-mechanism:SCRAM-SHA-256}")
    private String saslMechanism = "SCRAM-SHA-256";

    @Value("${app.kafka.username:}")
    private String saslUsername = "";

    @Value("${app.kafka.password:}")
    private String saslPassword = "";

    @Value("${app.kafka.sasl-jaas-config:}")
    private String saslJaasConfig = "";

    @Value("${app.kafka.ssl.ca-cert:}")
    private String sslCaCert = "";

    @Value("${app.kafka.ssl.client-cert:}")
    private String sslClientCert = "";

    @Value("${app.kafka.ssl.client-key:}")
    private String sslClientKey = "";

    @Value("${app.kafka.ssl.key-password:}")
    private String sslKeyPassword = "";

    @Value("${app.kafka.ssl.truststore-location:}")
    private String sslTruststoreLocation = "";

    @Value("${app.kafka.ssl.truststore-password:}")
    private String sslTruststorePassword = "";

    @Value("${app.kafka.ssl.truststore-type:}")
    private String sslTruststoreType = "";

    @Value("${app.kafka.ssl.keystore-location:}")
    private String sslKeystoreLocation = "";

    @Value("${app.kafka.ssl.keystore-password:}")
    private String sslKeystorePassword = "";

    @Value("${app.kafka.ssl.keystore-type:}")
    private String sslKeystoreType = "";

    @Value("${app.kafka.ssl.endpoint-identification-algorithm:https}")
    private String sslEndpointIdentificationAlgorithm = "https";

    @Bean
    public KafkaAdmin kafkaAdmin() {
        SslBundles sslBundles = sslBundlesProvider != null ? sslBundlesProvider.getIfAvailable() : null;
        Map<String, Object> configs = kafkaProperties != null
                ? new HashMap<>(kafkaProperties.buildAdminProperties(sslBundles))
                : new HashMap<>();
        applyBootstrapServers(configs, AdminClientConfig.BOOTSTRAP_SERVERS_CONFIG);
        configs.putAll(buildSecurityProperties());
        KafkaAdmin admin = new KafkaAdmin(configs);
        admin.setFatalIfBrokerNotAvailable(false);
        admin.setAutoCreate(autoCreateTopics);
        return admin;
    }

    @Bean
    @ConditionalOnProperty(name = "spring.kafka.topic.auto-create", havingValue = "true", matchIfMissing = false)
    public NewTopic paymentReceiptTopic() {
        return TopicBuilder.name(PAYMENT_RECEIPT_TOPIC)
                .partitions(Math.max(1, topicPartitions))
                .replicas(Math.max(1, topicReplicas))
                .build();
    }

    @Bean
    @ConditionalOnProperty(name = "spring.kafka.topic.auto-create", havingValue = "true", matchIfMissing = false)
    public NewTopic paymentReceiptDlqTopic() {
        return TopicBuilder.name(PAYMENT_RECEIPT_DLQ_TOPIC)
                .partitions(Math.max(1, topicPartitions))
                .replicas(Math.max(1, topicReplicas))
                .build();
    }

    @Bean
    public ProducerFactory<String, PaymentSuccessEvent> producerFactory() {
        SslBundles sslBundles = sslBundlesProvider != null ? sslBundlesProvider.getIfAvailable() : null;
        Map<String, Object> configProps = kafkaProperties != null
                ? new HashMap<>(kafkaProperties.buildProducerProperties(sslBundles))
                : new HashMap<>();
        applyBootstrapServers(configProps, ProducerConfig.BOOTSTRAP_SERVERS_CONFIG);
        configProps.put(ProducerConfig.KEY_SERIALIZER_CLASS_CONFIG, StringSerializer.class);
        configProps.put(ProducerConfig.VALUE_SERIALIZER_CLASS_CONFIG, JsonSerializer.class);
        configProps.put(ProducerConfig.ENABLE_IDEMPOTENCE_CONFIG, true);
        configProps.put(ProducerConfig.ACKS_CONFIG, "all");
        configProps.put(ProducerConfig.RETRIES_CONFIG, 3);
        configProps.put(ProducerConfig.MAX_BLOCK_MS_CONFIG, hasText(maxBlockMs) ? maxBlockMs : "10000");
        configProps.put(ProducerConfig.LINGER_MS_CONFIG, 5);
        configProps.put(ProducerConfig.BATCH_SIZE_CONFIG, 32768);
        configProps.put(ProducerConfig.COMPRESSION_TYPE_CONFIG, hasText(compressionType) ? compressionType.trim() : "snappy");
        configProps.putAll(buildSecurityProperties());
        return new DefaultKafkaProducerFactory<>(configProps);
    }

    @Bean
    public DefaultKafkaConsumerFactoryCustomizer aivenConsumerSecurityCustomizer() {
        return consumerFactory -> {
            Map<String, Object> securityProps = buildSecurityProperties();
            if (!securityProps.isEmpty()) {
                consumerFactory.updateConfigs(securityProps);
            }
        };
    }

    @Bean
    public KafkaTemplate<String, PaymentSuccessEvent> kafkaTemplate() {
        return new KafkaTemplate<>(producerFactory());
    }

    @Bean
    public DefaultErrorHandler kafkaErrorHandler(KafkaTemplate<String, PaymentSuccessEvent> template) {
        DeadLetterPublishingRecoverer recoverer = new DeadLetterPublishingRecoverer(
                template,
                (record, ex) -> new TopicPartition(PAYMENT_RECEIPT_DLQ_TOPIC, record.partition())
        );

        ExponentialBackOffWithMaxRetries backOff = new ExponentialBackOffWithMaxRetries(3);
        backOff.setInitialInterval(1000L);
        backOff.setMultiplier(2.0);
        backOff.setMaxInterval(10000L);

        return new DefaultErrorHandler(recoverer, backOff);
    }

    /**
     * Builds Kafka client SSL / SASL properties for managed Aiven Kafka.
     * Returns an empty map when no security settings are configured.
     */
    public Map<String, Object> buildSecurityProperties() {
        Map<String, Object> props = new HashMap<>();
        String protocol = resolveSecurityProtocol();
        if (!hasText(protocol)) {
            return props;
        }

        props.put(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG, protocol);

        if (protocol.startsWith("SASL_")) {
            configureSaslProperties(props);
        }

        if (protocol.contains("SSL")) {
            configureSslProperties(props);
        }

        return props;
    }

    private void applyBootstrapServers(Map<String, Object> configs, String key) {
        Object existing = configs.get(key);
        boolean missing = existing == null
                || (existing instanceof String s && !hasText(s))
                || (existing instanceof Collection<?> c && c.isEmpty());
        if (missing) {
            configs.put(key, hasText(bootstrapServers) ? bootstrapServers.trim() : "localhost:9092");
        }
    }

    private String resolveSecurityProtocol() {
        if (hasText(securityProtocol)) {
            return securityProtocol.trim().toUpperCase(Locale.ROOT);
        }
        boolean hasSasl = hasText(saslJaasConfig) || (hasText(saslUsername) && hasText(saslPassword));
        boolean hasTruststore = hasText(sslCaCert) || hasText(sslTruststoreLocation);
        boolean isAivenHost = hasText(bootstrapServers)
                && bootstrapServers.toLowerCase(Locale.ROOT).contains("aivencloud.com");
        if (hasSasl) {
            return (hasTruststore || isAivenHost) ? "SASL_SSL" : "SASL_PLAINTEXT";
        }
        boolean hasKeystore = (hasText(sslClientCert) && hasText(sslClientKey)) || hasText(sslKeystoreLocation);
        if (hasTruststore || hasKeystore) {
            return "SSL";
        }
        return "";
    }

    private void configureSaslProperties(Map<String, Object> props) {
        String mechanism = hasText(saslMechanism)
                ? saslMechanism.trim().toUpperCase(Locale.ROOT)
                : "SCRAM-SHA-256";
        props.put(SaslConfigs.SASL_MECHANISM, mechanism);

        if (hasText(saslJaasConfig)) {
            props.put(SaslConfigs.SASL_JAAS_CONFIG, saslJaasConfig.trim());
        } else if (hasText(saslUsername) && hasText(saslPassword)) {
            props.put(SaslConfigs.SASL_JAAS_CONFIG, buildSaslJaasConfig(mechanism, saslUsername.trim(), saslPassword));
        }
    }

    private void configureSslProperties(Map<String, Object> props) {
        if (hasText(sslCaCert)) {
            props.put(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG, "PEM");
            props.put(SslConfigs.SSL_TRUSTSTORE_CERTIFICATES_CONFIG, normalizePem(sslCaCert));
        } else if (hasText(sslTruststoreLocation)) {
            props.put(SslConfigs.SSL_TRUSTSTORE_LOCATION_CONFIG, sslTruststoreLocation.trim());
            if (hasText(sslTruststoreType)) {
                props.put(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG, sslTruststoreType.trim());
            }
            if (hasText(sslTruststorePassword)) {
                props.put(SslConfigs.SSL_TRUSTSTORE_PASSWORD_CONFIG, sslTruststorePassword);
            }
        }

        if (hasText(sslClientCert) && hasText(sslClientKey)) {
            props.put(SslConfigs.SSL_KEYSTORE_TYPE_CONFIG, "PEM");
            props.put(SslConfigs.SSL_KEYSTORE_CERTIFICATE_CHAIN_CONFIG, normalizePem(sslClientCert));
            props.put(SslConfigs.SSL_KEYSTORE_KEY_CONFIG, normalizePem(sslClientKey));
            if (hasText(sslKeyPassword)) {
                props.put(SslConfigs.SSL_KEY_PASSWORD_CONFIG, sslKeyPassword);
            }
        } else if (hasText(sslKeystoreLocation)) {
            props.put(SslConfigs.SSL_KEYSTORE_LOCATION_CONFIG, sslKeystoreLocation.trim());
            if (hasText(sslKeystoreType)) {
                props.put(SslConfigs.SSL_KEYSTORE_TYPE_CONFIG, sslKeystoreType.trim());
            }
            if (hasText(sslKeystorePassword)) {
                props.put(SslConfigs.SSL_KEYSTORE_PASSWORD_CONFIG, sslKeystorePassword);
            }
            if (hasText(sslKeyPassword)) {
                props.put(SslConfigs.SSL_KEY_PASSWORD_CONFIG, sslKeyPassword);
            }
        }

        if (hasText(sslEndpointIdentificationAlgorithm)) {
            String alg = sslEndpointIdentificationAlgorithm.trim();
            props.put(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG,
                    "none".equalsIgnoreCase(alg) ? "" : alg);
        }
    }

    static String buildSaslJaasConfig(String mechanism, String username, String password) {
        String loginModule = "PLAIN".equals(mechanism)
                ? "org.apache.kafka.common.security.plain.PlainLoginModule"
                : "org.apache.kafka.common.security.scram.ScramLoginModule";
        return String.format("%s required username=\"%s\" password=\"%s\";",
                loginModule, escapeJaasValue(username), escapeJaasValue(password));
    }

    static String normalizePem(String raw) {
        String normalized = raw.trim();
        if (normalized.length() >= 2
                && ((normalized.startsWith("\"") && normalized.endsWith("\""))
                || (normalized.startsWith("'") && normalized.endsWith("'")))) {
            normalized = normalized.substring(1, normalized.length() - 1);
        }
        return normalized
                .replace("\\r\\n", "\n")
                .replace("\\n", "\n")
                .replace("\r\n", "\n")
                .trim();
    }

    private static String escapeJaasValue(String value) {
        return value.replace("\\", "\\\\").replace("\"", "\\\"");
    }

    private static boolean hasText(String value) {
        return value != null && !value.isBlank();
    }
}

package com.group6.healthcare;

import com.group6.healthcare.auth.entity.PasswordResetToken;
import com.group6.healthcare.auth.entity.RefreshToken;
import com.group6.healthcare.auth.filter.JwtAuthenticationFilter;
import com.group6.healthcare.auth.service.JwtService;
import com.group6.healthcare.clinic.dto.SlotResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorLeave;
import com.group6.healthcare.clinic.entity.DoctorReview;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.EarlyConsultationInvitation;
import com.group6.healthcare.clinic.entity.EarlyInvitationStatus;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.PharmacyOrder;
import com.group6.healthcare.clinic.entity.PharmacyOrderStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.QueueAuditEvent;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.TriageAttachment;
import com.group6.healthcare.config.JwtProperties;
import com.group6.healthcare.config.MailConfig;
import com.group6.healthcare.notification.entity.UserNotification;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.pharmacy.dto.CartItemResponse;
import com.group6.healthcare.pharmacy.dto.CommerceOrderResponse;
import com.group6.healthcare.pharmacy.dto.MedicineResponse;
import com.group6.healthcare.pharmacy.entity.CommerceOrderStatus;
import com.group6.healthcare.pharmacy.entity.CommercePaymentStatus;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.MedicineCategory;
import com.group6.healthcare.pharmacy.entity.PharmacyCart;
import com.group6.healthcare.pharmacy.entity.PharmacyCartItem;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrder;
import com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrderItem;
import com.group6.healthcare.user.entity.User;
import jakarta.persistence.PrePersist;
import jakarta.persistence.PreUpdate;
import jakarta.servlet.FilterChain;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.apache.kafka.clients.consumer.ConsumerRecord;
import org.apache.kafka.common.TopicPartition;
import org.junit.jupiter.api.Test;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.listener.DeadLetterPublishingRecoverer;
import org.springframework.kafka.listener.DefaultErrorHandler;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;
import org.springframework.test.util.ReflectionTestUtils;

import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;
import java.util.function.BiFunction;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

class FinalEntityDtoConfigAndSmallBranchSweepTest {

    @Test
    void coversKafkaDlqDestinationResolver() {
        KafkaPaymentConfig cfg = new KafkaPaymentConfig();
        @SuppressWarnings("unchecked")
        KafkaTemplate<String, PaymentSuccessEvent> template = mock(KafkaTemplate.class);
        DefaultErrorHandler handler = cfg.kafkaErrorHandler(template);
        assertNotNull(handler);

        Object failureTracker = ReflectionTestUtils.getField(handler, "failureTracker");
        DeadLetterPublishingRecoverer recoverer =
                (DeadLetterPublishingRecoverer) ReflectionTestUtils.getField(failureTracker, "recoverer");
        @SuppressWarnings("unchecked")
        BiFunction<ConsumerRecord<?, ?>, Exception, TopicPartition> resolver =
                (BiFunction<ConsumerRecord<?, ?>, Exception, TopicPartition>)
                        ReflectionTestUtils.getField(recoverer, "destinationResolver");

        ConsumerRecord<String, String> rec = new ConsumerRecord<>("topic", 2, 0L, "k", "v");
        TopicPartition dlq = resolver.apply(rec, new RuntimeException("boom"));
        assertEquals(KafkaPaymentConfig.PAYMENT_RECEIPT_DLQ_TOPIC, dlq.topic());
        assertEquals(2, dlq.partition());
    }

    @Test
    void coversEntityLifecycleCallbacksDtosConfigPropertiesAndJwtFilter() throws Exception {
        List<Class<?>> entities = List.of(
                DoctorScheduleTemplate.class,
                QueueAuditEvent.class,
                EarlyConsultationInvitation.class,
                TriageAttachment.class,
                AppointmentWindow.class,
                DoctorSlot.class,
                Doctor.class,
                ConsultationSession.class,
                DoctorReview.class,
                TriageAssessment.class,
                Hospital.class,
                PharmacyOrder.class,
                DoctorLeave.class,
                PrescriptionItem.class,
                Appointment.class,
                Prescription.class,
                RefreshToken.class,
                PasswordResetToken.class,
                MedicineCategory.class,
                PharmacyCommerceOrder.class,
                PharmacyCommerceOrderItem.class,
                PharmacyCart.class,
                Medicine.class,
                PharmacyCartItem.class,
                UserNotification.class,
                User.class
        );

        OffsetDateTime now = OffsetDateTime.now();
        for (Class<?> entityClass : entities) {
            Object blank = entityClass.getDeclaredConstructor().newInstance();
            invokeLifecycle(blank, PrePersist.class);

            Object populated = entityClass.getDeclaredConstructor().newInstance();
            presetFieldIfPresent(populated, "createdAt", now);
            presetFieldIfPresent(populated, "updatedAt", now);
            presetFieldIfPresent(populated, "sentAt", now);
            presetFieldIfPresent(populated, "slotDurationMinutes", 20);
            presetFieldIfPresent(populated, "timezone", "Asia/Kolkata");
            presetFieldIfPresent(populated, "mealTimingCsv", MealTiming.AFTER_DINNER.name());
            presetStatusIfPresent(populated);

            invokeLifecycle(populated, PrePersist.class);
            invokeLifecycle(populated, PreUpdate.class);
        }

        // PrescriptionItem timing CSV branches
        PrescriptionItem rxItem = new PrescriptionItem();
        rxItem.setMealTimingCsv("   ");
        assertEquals(List.of(MealTiming.UNSPECIFIED), rxItem.getMealTimingList());
        rxItem.setMealTimingCsv(" ,UNKNOWN_VAL, AFTER_BREAKFAST ");
        assertEquals(List.of(MealTiming.AFTER_BREAKFAST), rxItem.getMealTimingList());
        rxItem.setMealTimingList(null);
        assertEquals(MealTiming.UNSPECIFIED.name(), rxItem.getMealTimingCsv());
        rxItem.setMealTimingList(List.of());
        assertEquals(MealTiming.UNSPECIFIED.name(), rxItem.getMealTimingCsv());
        rxItem.setMealTimingList(List.of(MealTiming.UNSPECIFIED, MealTiming.AFTER_DINNER));
        assertEquals(MealTiming.UNSPECIFIED.name(), rxItem.getMealTimingCsv());

        // RefreshToken active/expired/revoked branches
        RefreshToken expired = RefreshToken.builder()
                .userId(UUID.randomUUID())
                .tokenHash("h")
                .expiresAt(now.minusMinutes(5))
                .revoked(false)
                .build();
        assertFalse(expired.isActive());

        // DTO branches
        SlotResponse bookedSlot = new SlotResponse(UUID.randomUUID(), UUID.randomUUID(), now, true);
        assertEquals(6, bookedSlot.bookedCount());
        assertEquals(0, bookedSlot.remainingCapacity());
        SlotResponse freeSlot = new SlotResponse(UUID.randomUUID(), UUID.randomUUID(), now, false);
        assertEquals(0, freeSlot.bookedCount());
        assertEquals(6, freeSlot.remainingCapacity());

        PharmacyCommerceOrder nullItemsOrder = PharmacyCommerceOrder.builder()
                .id(UUID.randomUUID())
                .orderNumber("PC-1")
                .userId(UUID.randomUUID())
                .orderStatus(CommerceOrderStatus.PLACED)
                .paymentStatus(CommercePaymentStatus.SUCCESS)
                .items(null)
                .build();
        assertTrue(CommerceOrderResponse.from(nullItemsOrder).items().isEmpty());

        MedicineCategory cat = MedicineCategory.builder().id(UUID.randomUUID()).name("Analgesics").build();
        Medicine noCatMed = Medicine.builder().id(UUID.randomUUID()).name("Paracetamol").pricePaise(500L).discountedPricePaise(0L).stockQuantity(10).build();
        assertNull(MedicineResponse.from(noCatMed).categoryId());
        Medicine withCatMed = Medicine.builder().id(UUID.randomUUID()).category(cat).name("Paracetamol").pricePaise(500L).discountedPricePaise(400L).stockQuantity(10).build();
        assertEquals(cat.getId(), MedicineResponse.from(withCatMed).categoryId());

        PharmacyCartItem ciNoDiscount = PharmacyCartItem.builder().id(UUID.randomUUID()).medicine(noCatMed).quantity(2).build();
        assertEquals(500L, CartItemResponse.from(ciNoDiscount).effectivePricePaise());
        PharmacyCartItem ciDiscount = PharmacyCartItem.builder().id(UUID.randomUUID()).medicine(withCatMed).quantity(2).build();
        assertEquals(400L, CartItemResponse.from(ciDiscount).effectivePricePaise());

        // JwtProperties & MailConfig branches
        String secret32 = "01234567890123456789012345678901";
        assertThrows(IllegalStateException.class, () -> new JwtProperties(null, 10, 1, "iss"));
        assertThrows(IllegalStateException.class, () -> new JwtProperties("   ", 10, 1, "iss"));
        assertThrows(IllegalStateException.class, () -> new JwtProperties("too-short", 10, 1, "iss"));
        JwtProperties defaults = new JwtProperties(secret32, 0, 0, "  ");
        assertEquals(15, defaults.accessTokenValidityMinutes());
        assertEquals(7, defaults.refreshTokenValidityDays());
        assertEquals("smart-healthcare", defaults.issuer());
        JwtProperties custom = new JwtProperties(secret32, 30, 14, "custom-iss");
        assertEquals("custom-iss", custom.issuer());

        MailConfig blankMail = new MailConfig();
        ReflectionTestUtils.setField(blankMail, "host", "localhost");
        ReflectionTestUtils.setField(blankMail, "port", 25);
        ReflectionTestUtils.setField(blankMail, "username", "  ");
        ReflectionTestUtils.setField(blankMail, "password", "  ");
        assertNotNull(blankMail.javaMailSender());

        MailConfig nullMail = new MailConfig();
        ReflectionTestUtils.setField(nullMail, "host", "localhost");
        ReflectionTestUtils.setField(nullMail, "port", 25);
        ReflectionTestUtils.setField(nullMail, "username", " user@example.com ");
        ReflectionTestUtils.setField(nullMail, "password", " abcd efgh ");
        assertNotNull(nullMail.javaMailSender());

        // JwtAuthenticationFilter non-bearer & missing header branches
        JwtAuthenticationFilter filter = new JwtAuthenticationFilter(mock(JwtService.class));
        FilterChain chain = mock(FilterChain.class);
        HttpServletRequest emptyReq = new MockHttpServletRequest();
        HttpServletResponse resp = new MockHttpServletResponse();
        filter.doFilter(emptyReq, resp, chain);

        MockHttpServletRequest basicReq = new MockHttpServletRequest();
        basicReq.addHeader("Authorization", "Basic dXNlcjpwYXNz");
        filter.doFilter(basicReq, resp, chain);
        verify(chain).doFilter(eq(basicReq), any());
    }

    private static void invokeLifecycle(Object target, Class<? extends java.lang.annotation.Annotation> ann) throws Exception {
        for (Method m : target.getClass().getDeclaredMethods()) {
            if (m.isAnnotationPresent(ann)) {
                m.setAccessible(true);
                m.invoke(target);
            }
        }
    }

    private static void presetFieldIfPresent(Object target, String name, Object val) throws Exception {
        try {
            Field f = target.getClass().getDeclaredField(name);
            f.setAccessible(true);
            if (f.getType().isAssignableFrom(val.getClass()) || (val instanceof Integer && f.getType() == int.class)) {
                f.set(target, val);
            }
        } catch (NoSuchFieldException ignored) {
        }
    }

    private static void presetStatusIfPresent(Object target) throws Exception {
        try {
            Field f = target.getClass().getDeclaredField("status");
            f.setAccessible(true);
            Class<?> t = f.getType();
            if (t == AppointmentWindowStatus.class) f.set(target, AppointmentWindowStatus.FULL);
            else if (t == EarlyInvitationStatus.class) f.set(target, EarlyInvitationStatus.ACCEPTED);
            else if (t == ConsultationSessionStatus.class) f.set(target, ConsultationSessionStatus.IN_PROGRESS);
            else if (t == PharmacyOrderStatus.class) f.set(target, PharmacyOrderStatus.DISPENSED);
            else if (t == AppointmentStatus.class) f.set(target, AppointmentStatus.CONFIRMED);
            else if (t == PrescriptionStatus.class) f.set(target, PrescriptionStatus.SIGNED);
        } catch (NoSuchFieldException ignored) {
        }
    }
}


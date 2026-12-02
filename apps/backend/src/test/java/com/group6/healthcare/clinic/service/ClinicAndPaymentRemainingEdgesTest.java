package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.dto.AppointmentResponse;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.DoctorResponse;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PrescriptionResponse;
import com.group6.healthcare.clinic.dto.TriageResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorReview;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.entity.MealTiming;
import com.group6.healthcare.clinic.entity.PharmacyOrder;
import com.group6.healthcare.clinic.entity.PharmacyOrderStatus;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.common.dto.ApiResponse;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.config.CloudinaryConfig;
import com.group6.healthcare.config.RedisConfig;
import com.group6.healthcare.payment.config.KafkaPaymentConfig;
import com.group6.healthcare.payment.controller.PaymentTestbenchController;
import com.group6.healthcare.payment.dto.CancelAndRefundRequest;
import com.group6.healthcare.payment.dto.CreatePaymentOrderRequest;
import com.group6.healthcare.payment.dto.VerifyPaymentRequest;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.payment.repository.PaymentRefundRepository;
import com.group6.healthcare.payment.service.MinioStorageService;
import com.group6.healthcare.payment.service.NotificationAuditService;
import com.group6.healthcare.payment.service.NotificationAuditServiceI;
import com.group6.healthcare.payment.service.OutboxEventService;
import com.group6.healthcare.payment.service.PaymentReceiptEmailService;
import com.group6.healthcare.payment.service.PaymentService;
import com.group6.healthcare.payment.service.PdfReceiptGeneratorService;
import com.group6.healthcare.payment.service.RefundService;
import com.group6.healthcare.payment.service.WhatsAppNotificationService;
import com.group6.healthcare.pharmacy.dto.PharmacyCheckoutRequest;
import com.group6.healthcare.pharmacy.entity.Medicine;
import com.group6.healthcare.pharmacy.entity.PharmacyCart;
import com.group6.healthcare.pharmacy.entity.PharmacyCartItem;
import com.group6.healthcare.pharmacy.repository.MedicineRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartItemRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCartRepository;
import com.group6.healthcare.pharmacy.repository.PharmacyCommerceOrderRepository;
import com.group6.healthcare.pharmacy.service.PharmacyCommerceOrderService;
import com.group6.healthcare.user.entity.Role;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import com.razorpay.Order;
import com.razorpay.OrderClient;
import com.razorpay.PaymentClient;
import com.razorpay.RazorpayClient;
import com.razorpay.RazorpayException;
import org.json.JSONObject;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.connection.RedisConnectionFactory;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ValueOperations;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.http.MediaType;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.web.client.RestClient;

import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyDouble;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class ClinicAndPaymentRemainingEdgesTest {

    @Test
    void configsEntitiesAndDtosCoverConstructorsAndHooks() {
        KafkaPaymentConfig kafkaCfg = new KafkaPaymentConfig();
        ReflectionTestUtils.setField(kafkaCfg, "bootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(kafkaCfg, "maxBlockMs", "2000");
        ReflectionTestUtils.setField(kafkaCfg, "autoCreateTopics", true);
        assertThat(kafkaCfg.paymentReceiptTopic().name()).isEqualTo(KafkaPaymentConfig.PAYMENT_RECEIPT_TOPIC);
        assertThat(kafkaCfg.paymentReceiptDlqTopic().name()).isEqualTo(KafkaPaymentConfig.PAYMENT_RECEIPT_DLQ_TOPIC);
        assertThat(kafkaCfg.kafkaErrorHandler(kafkaCfg.kafkaTemplate())).isNotNull();

        RedisConfig redisCfg = new RedisConfig();
        RedisConnectionFactory cf = mock(RedisConnectionFactory.class);
        assertThat(redisCfg.stringRedisTemplate(cf)).isNotNull();
        assertThat(redisCfg.redisTemplate(cf)).isNotNull();

        CloudinaryConfig clCfg = new CloudinaryConfig();
        assertThat(clCfg.cloudinary("name", "key", "sec")).isNotNull();

        for (MealTiming mt : MealTiming.values()) {
            assertThat(mt.label()).isNotNull();
        }

        PharmacyOrder po = PharmacyOrder.builder().prescriptionId(UUID.randomUUID()).patientId(UUID.randomUUID()).build();
        ReflectionTestUtils.invokeMethod(po, "onCreate");
        ReflectionTestUtils.invokeMethod(po, "onUpdate");
        assertThat(po.getStatus()).isEqualTo(PharmacyOrderStatus.NEW);

        PrescriptionItem pItem = new PrescriptionItem();
        pItem.setMealTimingList(null);
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.UNSPECIFIED);
        pItem.setMealTimingList(List.of(MealTiming.BEFORE_BREAKFAST, MealTiming.UNSPECIFIED));
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.UNSPECIFIED);
        pItem.setMealTimingList(List.of(MealTiming.BEFORE_BREAKFAST, MealTiming.AFTER_DINNER));
        pItem.setMealTimingCsv("BEFORE_BREAKFAST, ,UNKNOWN_VALUE,AFTER_DINNER");
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.BEFORE_BREAKFAST, MealTiming.AFTER_DINNER);
        pItem.setMealTimingCsv("UNKNOWN_ONLY");
        assertThat(pItem.getMealTimingList()).containsExactly(MealTiming.UNSPECIFIED);

        Doctor doc = Doctor.builder().fullName("D").specialty("S").hospital("H").build();
        ReflectionTestUtils.invokeMethod(doc, "onCreate");
        ReflectionTestUtils.invokeMethod(doc, "onUpdate");
        Hospital hosp = Hospital.builder().name("H").build();
        ReflectionTestUtils.invokeMethod(hosp, "onCreate");
        DoctorReview rev = DoctorReview.builder().appointmentId(UUID.randomUUID()).rating(5).build();
        ReflectionTestUtils.invokeMethod(rev, "onCreate");
        assertThat(rev.getCreatedAt()).isNotNull();

        UUID id = UUID.randomUUID();
        OffsetDateTime now = OffsetDateTime.now();
        new AppointmentResponse(id, id, "P", id, "D", "S", "H", null, id, now, id,
                ConsultationType.VIDEO, Urgency.ROUTINE, AppointmentStatus.BOOKED, "c", "n", now, now, List.of());
        new AppointmentResponse(id, id, "P", id, "D", "S", "H", null, id, now, id,
                ConsultationType.VIDEO, Urgency.ROUTINE, AppointmentStatus.BOOKED, "c", "n", now, now);
        new AppointmentResponse(id, id, "P", id, "D", "S", "H", null, id, now, id,
                ConsultationType.VIDEO, Urgency.ROUTINE, AppointmentStatus.BOOKED, "c", "n", now, now, List.of(), null, null, null, null);
        assertThat(new DoctorResponse(id, "D", "S", "H", id, null, BigDecimal.TEN, "bio", List.of(), 1).reviewCount()).isEqualTo(0);
        assertThat(new TriageResponse(id, id, "C", List.of(), 1, 2, false, false, false, Urgency.ROUTINE, "r", "S", now).aiPowered()).isFalse();
        assertThat(new PrescriptionResponse(id, id, id, "Pat", id, "D", "S", "H",
                PrescriptionStatus.DRAFT, null, null, null, "notes", null, null, List.of(), now, now).doctorLicense())
                .isEqualTo("NMC/SMC-VERIFIED");
        assertThat(ApiResponse.fail("err").message()).isEqualTo("err");
    }

    @Test
    void patientHistorySummaryServiceCoversAiAndEdgeFallbacks() {
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        PrescriptionItemRepository itemRepo = mock(PrescriptionItemRepository.class);

        PatientHistorySummaryService svc = new PatientHistorySummaryService(
                apptRepo, docRepo, slotRepo, userRepo, triageRepo, sessRepo, rxRepo, itemRepo, new ObjectMapper());

        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        ReflectionTestUtils.setField(svc, "restClient", builder.build());
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "http://localhost:8001");

        UUID apptId = UUID.randomUUID();
        UUID prevApptId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. A").specialty("Cardiology").build();
        Appointment currentAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.CONFIRMED).consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE).build();
        Appointment priorAppt = Appointment.builder().id(prevApptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.COMPLETED).consultationType(ConsultationType.VIDEO).urgency(Urgency.ROUTINE)
                .chiefComplaint("BP check").build();
        User pat = User.builder().id(patId).fullName("Pat").dateOfBirth(LocalDate.of(1990, 1, 1))
                .gender("PREFER_NOT_TO_SAY").allergies("Dust").conditions("Asthma").build();
        TriageAssessment badJsonAssessment = TriageAssessment.builder()
                .id(UUID.randomUUID()).patientId(patId).chiefComplaint("Cough")
                .symptomsJson("invalid-json").urgency(Urgency.ROUTINE).createdAt(OffsetDateTime.now()).build();

        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(currentAppt));
        when(userRepo.findById(patId)).thenReturn(Optional.of(pat));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(currentAppt, priorAppt));
        when(docRepo.findAllById(any())).thenReturn(List.of(doc));
        when(slotRepo.findAllById(any())).thenReturn(List.of(DoctorSlot.builder().id(slotId).slotAt(OffsetDateTime.now().minusDays(2)).build()));
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(badJsonAssessment));

        server.expect(requestTo("http://localhost:8001/summarize-patient-history"))
                .andRespond(withSuccess("{\"plain_language_summary\":\"AI summary ok\",\"key_highlights\":[\"Asthma\"],\"ai_powered\":true,\"disclaimer\":\"Advisory\"}", MediaType.APPLICATION_JSON));

        var resAi = svc.getPreVisitSummary(docUserId, apptId);
        assertThat(resAi.aiPowered()).isTrue();
        assertThat(resAi.plainLanguageSummary()).isEqualTo("AI summary ok");
        server.verify();

        // Now force fallback (empty AI url + no prior visits)
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "");
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of());
        var resFb = svc.getPreVisitSummary(docUserId, apptId);
        assertThat(resFb.aiPowered()).isFalse();
        assertThat(resFb.plainLanguageSummary()).contains("no prior visits");
    }

    @Test
    @SuppressWarnings("unchecked")
    void appointmentAndConsultationServicesCoverRemainingEdges() {
        UUID patId = UUID.randomUUID();
        UUID otherPat = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID otherSlotId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        FileStorageService fsSvc = mock(FileStorageService.class);
        RedisSlotReservationService redisSvc = mock(RedisSlotReservationService.class);

        AppointmentService apptSvc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, fsSvc);
        ReflectionTestUtils.setField(apptSvc, "redisSlotReservationService", redisSvc);

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. A").specialty("Med").build();
        DoctorSlot wrongDocSlot = DoctorSlot.builder().id(slotId).doctorId(UUID.randomUUID()).slotAt(OffsetDateTime.now().plusDays(1)).build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(wrongDocSlot));

        assertThatThrownBy(() -> apptSvc.book(patId, new BookAppointmentRequest(
                docId, slotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        DoctorSlot heldSlot = DoctorSlot.builder().id(otherSlotId).doctorId(docId).slotAt(OffsetDateTime.now().plusDays(1)).booked(false).build();
        when(slotRepo.findForUpdate(otherSlotId)).thenReturn(Optional.of(heldSlot));
        when(redisSvc.isSlotAvailableForPatient(otherSlotId, patId)).thenReturn(false);
        when(redisSvc.getHoldMetadata(otherSlotId, patId)).thenReturn(new RedisSlotReservationService.HoldMetadata(true, false, 60L));
        assertThatThrownBy(() -> apptSvc.book(patId, new BookAppointmentRequest(
                docId, otherSlotId, null, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(ConflictException.class);

        when(redisSvc.isSlotAvailableForPatient(otherSlotId, patId)).thenReturn(true);
        UUID badAssId = UUID.randomUUID();
        when(triageRepo.findById(badAssId)).thenReturn(Optional.of(
                TriageAssessment.builder().id(badAssId).patientId(otherPat).build()));
        assertThatThrownBy(() -> apptSvc.book(patId, new BookAppointmentRequest(
                docId, otherSlotId, badAssId, ConsultationType.VIDEO, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        Appointment cancelledAppt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(otherSlotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CANCELLED).urgency(Urgency.ROUTINE).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(cancelledAppt));
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.ACCEPT, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        cancelledAppt.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        cancelledAppt.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> apptSvc.bookFollowUp(patId, apptId, slotId, ConsultationType.VIDEO))
                .isInstanceOf(BusinessRuleException.class);
        heldSlot.setBooked(true);
        assertThatThrownBy(() -> apptSvc.bookFollowUp(patId, apptId, otherSlotId, ConsultationType.VIDEO))
                .isInstanceOf(ConflictException.class);
        heldSlot.setBooked(false);
        heldSlot.setSlotAt(OffsetDateTime.now().minusDays(1));
        assertThatThrownBy(() -> apptSvc.bookFollowUp(patId, apptId, otherSlotId, ConsultationType.VIDEO))
                .isInstanceOf(BusinessRuleException.class);
        heldSlot.setSlotAt(OffsetDateTime.now().plusDays(2));
        when(redisSvc.isSlotAvailableForPatient(otherSlotId, patId)).thenReturn(false);
        assertThatThrownBy(() -> apptSvc.bookFollowUp(patId, apptId, otherSlotId, ConsultationType.VIDEO))
                .isInstanceOf(ConflictException.class);

        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        ConsultationService consultSvc = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);
        StringRedisTemplate redisTpl = mock(StringRedisTemplate.class);
        ZSetOperations<String, String> zSet = mock(ZSetOperations.class);
        when(redisTpl.opsForZSet()).thenReturn(zSet);
        doThrow(new RuntimeException("redis down")).when(zSet).add(anyString(), anyString(), anyDouble());
        when(zSet.rangeByScore(anyString(), anyDouble(), anyDouble())).thenReturn(Set.of(
                "{\"id\":\"1\",\"appointmentId\":\"" + apptId + "\",\"senderId\":\"" + patId + "\",\"senderRole\":\"PATIENT\",\"type\":\"CHAT\",\"payload\":\"{\\\"text\\\":\\\"hello\\\"}\",\"timestamp\":100}"));
        ReflectionTestUtils.setField(consultSvc, "redisTemplate", redisTpl);
        ReflectionTestUtils.setField(consultSvc, "transactionManager", mock(PlatformTransactionManager.class));

        when(slotRepo.findById(otherSlotId)).thenReturn(Optional.of(heldSlot));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        assertThat(consultSvc.getOrCreateSession(apptId, patId).status()).isEqualTo(ConsultationSessionStatus.COMPLETED);

        cancelledAppt.setStatus(AppointmentStatus.CONFIRMED);
        heldSlot.setSlotAt(OffsetDateTime.now().minusHours(2));
        assertThatThrownBy(() -> consultSvc.getDialogueHistory(apptId, patId))
                .isInstanceOf(BusinessRuleException.class);

        heldSlot.setSlotAt(OffsetDateTime.now().plusMinutes(5));
        consultSvc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT", "{\"text\":\"hi\"}", 0L));
        assertThat(consultSvc.getDialogueHistory(apptId, patId)).hasSize(1);
    }

    @Test
    @SuppressWarnings("unchecked")
    void paymentRefundReceiptAndTestbenchCoverRemainingEdges() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        StringRedisTemplate redisTpl = mock(StringRedisTemplate.class);
        ValueOperations<String, String> valOps = mock(ValueOperations.class);
        when(redisTpl.opsForValue()).thenReturn(valOps);
        when(valOps.get(anyString())).thenThrow(new RuntimeException("redis down"));
        RedisSlotReservationService rHoldSvc = new RedisSlotReservationService();
        ReflectionTestUtils.setField(rHoldSvc, "redisTemplate", redisTpl);
        assertThat(rHoldSvc.isSlotAvailableForPatient(slotId, patId)).isTrue();
        assertThat(rHoldSvc.getHoldMetadata(slotId, patId).onHold()).isFalse();

        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        PdfReceiptGeneratorService pdfSvc = mock(PdfReceiptGeneratorService.class);
        PaymentReceiptEmailService emailSvc = mock(PaymentReceiptEmailService.class);

        PaymentService paySvc = new PaymentService(poRepo, userRepo, docRepo, pdfSvc, emailSvc);
        KafkaTemplate<String, PaymentSuccessEvent> kafkaTpl = mock(KafkaTemplate.class);
        OutboxEventService outboxSvc = mock(OutboxEventService.class);
        ReflectionTestUtils.setField(paySvc, "kafkaTemplate", kafkaTpl);
        ReflectionTestUtils.setField(paySvc, "outboxEventService", outboxSvc);
        paySvc.setCredentials("rzp_live_1", "sec_1");

        RazorpayClient rzpClient = new RazorpayClient("rzp_live_1", "sec_1");
        OrderClient ordClient = mock(OrderClient.class);
        ReflectionTestUtils.setField(rzpClient, "orders", ordClient);
        when(ordClient.create(any(JSONObject.class)))
                .thenReturn(new Order(new JSONObject("{\"id\":\"order_live_created\"}")))
                .thenThrow(new RazorpayException("api err"));
        ReflectionTestUtils.setField(paySvc, "dynamicRazorpayClient", rzpClient);
        when(poRepo.save(any())).thenAnswer(inv -> {
            PaymentOrder po = inv.getArgument(0);
            if (po.getId() == null) po.setId(UUID.randomUUID());
            return po;
        });
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, "Pat", "p@e.com", "+91", docId, patId, null, null), patId).razorpayOrderId())
                .isEqualTo("order_live_created");
        assertThat(paySvc.createOrder(new CreatePaymentOrderRequest(50000L, "Pat", "p@e.com", "+91", docId, patId, null, null), patId).razorpayOrderId())
                .startsWith("order_sim_");

        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest(" ", "p", "s")))
                .isInstanceOf(IllegalArgumentException.class);
        when(poRepo.findByRazorpayOrderIdForUpdate("order_missing")).thenReturn(Optional.empty());
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_missing", "p", "s")))
                .isInstanceOf(IllegalArgumentException.class);

        PaymentOrder livePending = PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .razorpayOrderId("order_live_pending").amountPaise(50000L).currency("INR").status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_live_pending")).thenReturn(Optional.of(livePending));
        assertThatThrownBy(() -> paySvc.verifyPayment(new VerifyPaymentRequest("order_live_pending", "", "")))
                .isInstanceOf(IllegalArgumentException.class);

        livePending.setStatus(PaymentOrder.Status.CREATED);
        doThrow(new RuntimeException("outbox err")).when(outboxSvc).recordPaymentSuccessEvent(any());
        when(kafkaTpl.send(anyString(), anyString(), any())).thenThrow(new RuntimeException("kafka err"));
        var verifiedSandbox = paySvc.verifyPayment(new VerifyPaymentRequest("order_live_pending", "pay_sim_1", "sandbox_signature"));
        assertThat(verifiedSandbox.status()).isEqualTo("PAID");

        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        PaymentTestbenchController tb = new PaymentTestbenchController(
                paySvc, poRepo, userRepo, docRepo, apptRepo, mock(PrescriptionRepository.class));
        ReflectionTestUtils.setField(tb, "kafkaBootstrapServers", "localhost:9092");
        ReflectionTestUtils.setField(tb, "mailHost", "smtp.gmail.com");
        ReflectionTestUtils.setField(tb, "mailPort", 587);
        ReflectionTestUtils.setField(tb, "mailUsername", "test@example.com");
        ReflectionTestUtils.setField(tb, "whatsappProvider", "meta");
        ReflectionTestUtils.setField(tb, "metaPhoneId", "123");
        ReflectionTestUtils.setField(tb, "twilioFrom", "+1415");
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        when(jdbc.queryForObject("SELECT 1", Integer.class)).thenThrow(new RuntimeException("db err"));
        ReflectionTestUtils.setField(tb, "jdbcTemplate", jdbc);
        when(userRepo.count()).thenThrow(new RuntimeException("repo err"));
        assertThat(tb.checkAllApis().getStatusCode().value()).isEqualTo(200);

        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        PaymentRefundRepository refRepo = mock(PaymentRefundRepository.class);
        NotificationAuditServiceI audit = mock(NotificationAuditServiceI.class);
        PaymentService paySvcMock = mock(PaymentService.class);
        RefundService refSvc = new RefundService(apptRepo, slotRepo, docRepo, poRepo, refRepo, audit, paySvcMock);
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(slotRepo.findById(slotId)).thenReturn(Optional.empty());
        assertThat(refSvc.getRefundPreview(apptId, patId, null).hoursRemaining()).isEqualTo(0.0);
        assertThatThrownBy(() -> refSvc.processCancelAndRefund(apptId, UUID.randomUUID(), null)).isInstanceOf(BusinessRuleException.class);
        appt.setStatus(AppointmentStatus.CANCELLED);
        assertThatThrownBy(() -> refSvc.processCancelAndRefund(apptId, patId, null)).isInstanceOf(BusinessRuleException.class);
        appt.setStatus(AppointmentStatus.COMPLETED);
        assertThatThrownBy(() -> refSvc.processCancelAndRefund(apptId, patId, null)).isInstanceOf(BusinessRuleException.class);

        appt.setStatus(AppointmentStatus.CONFIRMED);
        livePending.setRazorpayPaymentId("pay_live_999");
        when(poRepo.findFirstByAppointmentIdOrderByCreatedAtDesc(apptId)).thenReturn(Optional.of(livePending));
        when(refRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        PaymentClient payClient = mock(PaymentClient.class);
        ReflectionTestUtils.setField(rzpClient, "payments", payClient);
        when(payClient.refund(anyString(), any(JSONObject.class))).thenThrow(new RazorpayException("refund fail"));
        when(paySvcMock.getRazorpayClient()).thenReturn(rzpClient);
        assertThat(refSvc.processCancelAndRefund(apptId, patId, new CancelAndRefundRequest("busy", 30.0)).refundId())
                .startsWith("rfnd_test_");

        WhatsAppNotificationService waSvc = mock(WhatsAppNotificationService.class);
        MinioStorageService minioSvc = mock(MinioStorageService.class);
        NotificationAuditService realAudit = mock(NotificationAuditService.class);
        PaymentReceiptEmailService mailSvc = new PaymentReceiptEmailService();
        ReflectionTestUtils.setField(mailSvc, "mailSender", mock(JavaMailSender.class));
        ReflectionTestUtils.setField(mailSvc, "pdfGeneratorService", pdfSvc);
        ReflectionTestUtils.setField(mailSvc, "redisTemplate", redisTpl);
        ReflectionTestUtils.setField(mailSvc, "minioStorageService", minioSvc);
        ReflectionTestUtils.setField(mailSvc, "auditService", realAudit);
        ReflectionTestUtils.setField(mailSvc, "whatsAppService", waSvc);
        when(valOps.setIfAbsent(anyString(), anyString(), any())).thenThrow(new RuntimeException("redis down"));
        when(pdfSvc.generateReceiptPdf(any())).thenThrow(new RuntimeException("pdf fail")).thenReturn(new byte[] {1});
        when(waSvc.sendPaymentReceipt(any())).thenReturn(true).thenThrow(new RuntimeException("wa fail"));
        mailSvc.onPaymentSuccess(new PaymentSuccessEvent(apptId, " ", "P", "D", 50000L, "INR", "p_a", "order_sim_a", Instant.now(), "+91"));
        mailSvc.onPaymentSuccess(new PaymentSuccessEvent(apptId, " ", "P", "D", 50000L, "INR", "p_b", "order_sim_b", Instant.now(), "+91"));
        verify(realAudit, org.mockito.Mockito.atLeastOnce()).recordLog(any(), any(), any(), any(), any(), any());

        PharmacyCommerceOrderRepository coRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cRepo = mock(PharmacyCartRepository.class);
        PharmacyCommerceOrderService coSvc = new PharmacyCommerceOrderService(
                coRepo, cRepo, mock(PharmacyCartItemRepository.class), mock(MedicineRepository.class),
                userRepo, mock(PrescriptionRepository.class), null);
        User buyer = User.builder().id(patId).fullName("B").role(Role.PATIENT).build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(buyer));
        Medicine inactiveMed = Medicine.builder().id(UUID.randomUUID()).name("X").pricePaise(1000L).active(false).stockQuantity(5).build();
        PharmacyCart cart = PharmacyCart.builder().id(UUID.randomUUID()).userId(patId).build();
        cart.setItems(List.of(PharmacyCartItem.builder().cart(cart).medicine(inactiveMed).quantity(1).build()));
        when(cRepo.findByUserId(patId)).thenReturn(Optional.of(cart));
        assertThatThrownBy(() -> coSvc.createCheckoutOrder(patId, new PharmacyCheckoutRequest(
                "B", "999", "St", "C", "S", "123456", null, null))).isInstanceOf(IllegalArgumentException.class);
        inactiveMed.setActive(true);
        inactiveMed.setStockQuantity(0);
        assertThatThrownBy(() -> coSvc.createCheckoutOrder(patId, new PharmacyCheckoutRequest(
                "B", "999", "St", "C", "S", "123456", null, null))).isInstanceOf(IllegalArgumentException.class);
        inactiveMed.setStockQuantity(10);
        inactiveMed.setRequiresPrescription(true);
        assertThatThrownBy(() -> coSvc.createCheckoutOrder(patId, new PharmacyCheckoutRequest(
                "B", "999", "St", "C", "S", "123456", null, null, false))).isInstanceOf(IllegalArgumentException.class);
    }

    @Test
    @SuppressWarnings("unchecked")
    void sweepAdditionalBranchesAcrossServices() throws Exception {
        UUID patId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID apptId = UUID.randomUUID();

        // PaymentService: extractConfigValue & Kafka send success path
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        PaymentService paySvc = new PaymentService(
                poRepo, mock(UserRepository.class), mock(DoctorRepository.class),
                mock(PdfReceiptGeneratorService.class), mock(PaymentReceiptEmailService.class));
        KafkaTemplate<String, PaymentSuccessEvent> kafkaTpl = mock(KafkaTemplate.class);
        ReflectionTestUtils.setField(paySvc, "kafkaTemplate", kafkaTpl);
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue", "razorpay:\n  key-id: ${KEY:rzp_123}\n", "key-id"))
                .isEqualTo("rzp_123");
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue", "razorpay:\n  key-secret: plain_sec\n", "key-secret"))
                .isEqualTo("plain_sec");
        assertThat((String) ReflectionTestUtils.invokeMethod(paySvc, "extractConfigValue", "other: 1", "missing"))
                .isNull();
        PaymentOrder paid = PaymentOrder.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .razorpayOrderId("order_sb_k1").amountPaise(50000L).currency("INR").status(PaymentOrder.Status.CREATED).build();
        when(poRepo.findByRazorpayOrderIdForUpdate("order_sb_k1")).thenReturn(Optional.of(paid));
        when(poRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        paySvc.verifyPayment(new VerifyPaymentRequest("order_sb_k1", "pay_sb_1", "sig"));
        verify(kafkaTpl).send(anyString(), anyString(), any());

        // ConsultationService: pushSignal validation guards, DataIntegrity race, Redis dialogue write/delete success
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        ConsultationService cs = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);

        assertThatThrownBy(() -> cs.pushSignal(apptId, null)).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(apptId, new ConsultationSignalMessage(" ", patId, "P", "x", 0L))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "P", null, 0L))).isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> cs.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "P", "x".repeat(66000), 0L))).isInstanceOf(BusinessRuleException.class);

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("D").specialty("S").build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).build();
        Appointment appt = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        com.group6.healthcare.clinic.entity.ConsultationSession sess =
                com.group6.healthcare.clinic.entity.ConsultationSession.builder()
                        .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1")
                        .status(ConsultationSessionStatus.IN_PROGRESS).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(appt));
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));
        when(sessRepo.findByAppointmentId(apptId))
                .thenReturn(Optional.empty())
                .thenReturn(Optional.empty())
                .thenReturn(Optional.of(sess));
        when(sessRepo.saveAndFlush(any())).thenThrow(new org.springframework.dao.DataIntegrityViolationException("dup"));
        assertThat(cs.getOrCreateSession(apptId, patId).roomId()).isEqualTo("r1");

        StringRedisTemplate redisTpl = mock(StringRedisTemplate.class);
        ZSetOperations<String, String> zSet = mock(ZSetOperations.class);
        when(redisTpl.opsForZSet()).thenReturn(zSet);
        ReflectionTestUtils.setField(cs, "redisTemplate", redisTpl);
        cs.pushSignal(apptId, new ConsultationSignalMessage("TRANSCRIPT_CHUNK", patId, "PATIENT", "plain non-json payload", 0L));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(sess));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(apptRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        cs.endConsultation(apptId, docUserId, new com.group6.healthcare.clinic.dto.ConsultationEndRequest("t", "d", "o", "a", "f"));
        verify(redisTpl).delete("consultation:dialogue:" + apptId);

        // AppointmentService: doctorAction error branches on NO_SHOW
        AppointmentService apptSvc = new AppointmentService(
                apptRepo, docRepo, slotRepo, mock(TriageAssessmentRepository.class), userRepo, mock(FileStorageService.class));
        appt.setStatus(AppointmentStatus.NO_SHOW);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.START, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);
        assertThatThrownBy(() -> apptSvc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)))
                .isInstanceOf(BusinessRuleException.class);

        // PharmacyCommerceOrderService: non-SIGNED rx, forceBuy + live RazorpayClient + null discount price
        PharmacyCommerceOrderRepository coRepo = mock(PharmacyCommerceOrderRepository.class);
        PharmacyCartRepository cRepo = mock(PharmacyCartRepository.class);
        PrescriptionRepository rxRepo = mock(PrescriptionRepository.class);
        UserRepository buyerRepo = mock(UserRepository.class);
        PharmacyCommerceOrderService coSvc = new PharmacyCommerceOrderService(
                coRepo, cRepo, mock(PharmacyCartItemRepository.class), mock(MedicineRepository.class),
                buyerRepo, rxRepo, null);
        when(buyerRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("B").role(Role.PATIENT).build()));
        Medicine medNoDisc = Medicine.builder().id(UUID.randomUUID()).name("RxMed").pricePaise(2000L).stockQuantity(10)
                .active(true).requiresPrescription(true).build();
        PharmacyCart cart = PharmacyCart.builder().id(UUID.randomUUID()).userId(patId).build();
        cart.setItems(List.of(PharmacyCartItem.builder().cart(cart).medicine(medNoDisc).quantity(1).build()));
        when(cRepo.findByUserId(patId)).thenReturn(Optional.of(cart));
        UUID draftRxId = UUID.randomUUID();
        when(rxRepo.findById(draftRxId)).thenReturn(Optional.of(Prescription.builder().id(draftRxId).patientId(patId).status(PrescriptionStatus.DRAFT).build()));
        assertThatThrownBy(() -> coSvc.createCheckoutOrder(patId, new PharmacyCheckoutRequest(
                "B", "999", "St", "C", "S", "123456", draftRxId, null, false))).isInstanceOf(IllegalArgumentException.class);

        RazorpayClient rzp = new RazorpayClient("rzp_live", "sec");
        OrderClient ordClient = mock(OrderClient.class);
        ReflectionTestUtils.setField(rzp, "orders", ordClient);
        when(ordClient.create(any(JSONObject.class))).thenReturn(new Order(new JSONObject("{\"id\":\"order_pharm_live\"}")));
        ReflectionTestUtils.setField(coSvc, "razorpayClient", rzp);
        when(coRepo.save(any())).thenAnswer(inv -> {
            com.group6.healthcare.pharmacy.entity.PharmacyCommerceOrder o = inv.getArgument(0);
            o.setId(UUID.randomUUID());
            return o;
        });
        assertThat(coSvc.createCheckoutOrder(patId, new PharmacyCheckoutRequest(
                "B", "999", "St", "C", "S", "123456", null, null, true)).razorpayOrderId())
                .isEqualTo("order_pharm_live");

        // WhatsAppNotificationService: custom provider meta template exception -> twilio fallback + missing contentSid
        WhatsAppNotificationService wa = new WhatsAppNotificationService();
        java.net.http.HttpClient waClient = mock(java.net.http.HttpClient.class);
        java.net.http.HttpResponse<Object> winResp = mock(java.net.http.HttpResponse.class);
        when(winResp.statusCode()).thenReturn(400);
        when(winResp.body()).thenReturn("outside 24 hours");
        java.net.http.HttpResponse<Object> okResp = mock(java.net.http.HttpResponse.class);
        when(okResp.statusCode()).thenReturn(200);
        ReflectionTestUtils.setField(wa, "httpClient", waClient);
        ReflectionTestUtils.setField(wa, "provider", "other");
        ReflectionTestUtils.setField(wa, "metaAccessToken", "tok");
        ReflectionTestUtils.setField(wa, "metaPhoneNumberId", "123");
        ReflectionTestUtils.setField(wa, "twilioAccountSid", "sid");
        ReflectionTestUtils.setField(wa, "twilioAuthToken", "tauth");
        ReflectionTestUtils.setField(wa, "twilioFromNumber", "+1415");
        ReflectionTestUtils.setField(wa, "twilioContentSid", "HX");
        when(waClient.send(any(java.net.http.HttpRequest.class), any()))
                .thenReturn(winResp)
                .thenThrow(new java.io.IOException("tmpl err"))
                .thenReturn(okResp);
        assertThat(wa.sendPaymentReceipt(new PaymentSuccessEvent(
                apptId, "u@e.com", "P", "D", 50000L, "INR", "p", "o", Instant.now(), "9876543210"))).isTrue();
        ReflectionTestUtils.setField(wa, "twilioContentSid", "");
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919876543210", "body")).isTrue();
        assertThat((Boolean) ReflectionTestUtils.invokeMethod(wa, "sendViaTwilio", "+919876543210", "")).isFalse();
    }
}

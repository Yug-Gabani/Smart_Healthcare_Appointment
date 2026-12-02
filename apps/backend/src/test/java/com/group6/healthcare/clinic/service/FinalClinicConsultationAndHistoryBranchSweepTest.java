package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.config.BookingProperties;
import com.group6.healthcare.clinic.dto.BookAppointmentRequest;
import com.group6.healthcare.clinic.dto.ConsultationEndRequest;
import com.group6.healthcare.clinic.dto.ConsultationSignalMessage;
import com.group6.healthcare.clinic.dto.PatchAppointmentRequest;
import com.group6.healthcare.clinic.dto.PatientHistorySummaryResponse;
import com.group6.healthcare.clinic.entity.Appointment;
import com.group6.healthcare.clinic.entity.AppointmentStatus;
import com.group6.healthcare.clinic.entity.AppointmentWindow;
import com.group6.healthcare.clinic.entity.AppointmentWindowStatus;
import com.group6.healthcare.clinic.entity.ConsultationSession;
import com.group6.healthcare.clinic.entity.ConsultationSessionStatus;
import com.group6.healthcare.clinic.entity.ConsultationType;
import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Prescription;
import com.group6.healthcare.clinic.entity.PrescriptionItem;
import com.group6.healthcare.clinic.entity.PrescriptionStatus;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.AppointmentRepository;
import com.group6.healthcare.clinic.repository.AppointmentWindowRepository;
import com.group6.healthcare.clinic.repository.ConsultationSessionRepository;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.PrescriptionItemRepository;
import com.group6.healthcare.clinic.repository.PrescriptionRepository;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import com.group6.healthcare.common.exception.BusinessRuleException;
import com.group6.healthcare.common.exception.ConflictException;
import com.group6.healthcare.common.exception.ResourceNotFoundException;
import com.group6.healthcare.notification.service.UserNotificationService;
import com.group6.healthcare.payment.entity.PaymentOrder;
import com.group6.healthcare.payment.repository.PaymentOrderRepository;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyList;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class FinalClinicConsultationAndHistoryBranchSweepTest {

    @SuppressWarnings("unchecked")
    @Test
    void coversConsultationServiceRemainingBranches() {
        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        UserRepository userRepo = mock(UserRepository.class);

        ConsultationService svc = new ConsultationService(sessRepo, apptRepo, docRepo, slotRepo, userRepo);

        UUID apptId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID patId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();

        // Missing appointment, doctor, slot lambdas
        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.getOrCreateSession(apptId, docUserId));

        Appointment videoAppt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt));
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.getOrCreateSession(apptId, docUserId));

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. Who").build();
        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findById(slotId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.getOrCreateSession(apptId, docUserId));

        // Missing session in startConsultation / endConsultation
        DoctorSlot activeSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusMinutes(5)).build();
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(activeSlot));
        when(userRepo.findById(patId)).thenReturn(Optional.of(User.builder().id(patId).fullName("Pat").build()));
        when(userRepo.findById(docUserId)).thenReturn(Optional.of(User.builder().id(docUserId).fullName("Who").build()));

        ConsultationSession schedSess = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1")
                .status(ConsultationSessionStatus.SCHEDULED).build();
        when(sessRepo.findByAppointmentId(apptId))
                .thenReturn(Optional.of(schedSess))
                .thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.startConsultation(apptId, docUserId));

        videoAppt.setStatus(AppointmentStatus.CONFIRMED);
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.endConsultation(apptId, docUserId, new ConsultationEndRequest("", "", "", "", "")));

        // startConsultation when session already IN_PROGRESS + patient starts with null notificationService
        ConsultationSession inProgSess = ConsultationSession.builder()
                .id(UUID.randomUUID()).appointmentId(apptId).roomId("r1")
                .status(ConsultationSessionStatus.IN_PROGRESS).startedAt(OffsetDateTime.now()).build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(inProgSess));
        when(sessRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        ReflectionTestUtils.setField(svc, "notificationService", null);
        assertNotNull(svc.startConsultation(apptId, patId));

        // startConsultation with non-null notificationService where patient starts (isDoctor false branch on L387)
        UserNotificationService notif = mock(UserNotificationService.class);
        ReflectionTestUtils.setField(svc, "notificationService", notif);
        assertNotNull(svc.startConsultation(apptId, patId));

        // COMPLETED status + slotId == null + redisTemplate == null -> poll/clear/dialogue
        Appointment doneAppt = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId).slotId(null)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.COMPLETED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(doneAppt));
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(inProgSess));
        assertNotNull(svc.getDialogueHistory(apptId, patId));

        // pushSignal validation branches (null message, null type, blank type, missing payload, expired queue purge)
        assertThrows(BusinessRuleException.class, () -> svc.pushSignal(apptId, null));
        assertThrows(BusinessRuleException.class, () -> svc.pushSignal(apptId, new ConsultationSignalMessage(null, patId, null, "x", 0L)));
        assertThrows(BusinessRuleException.class, () -> svc.pushSignal(apptId, new ConsultationSignalMessage(" ", patId, null, "x", 0L)));

        // Expired local signal queues + self-sent signal filtered in pollSignalsLocal
        ReflectionTestUtils.setField(svc, "redisTemplate", null);
        videoAppt.setSlotId(slotId);
        videoAppt.setStatus(AppointmentStatus.CONFIRMED);
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt));
        java.util.Map<UUID, List<ConsultationSignalMessage>> sigQueues =
                (java.util.Map<UUID, List<ConsultationSignalMessage>>) ReflectionTestUtils.getField(svc, "signalQueues");
        List<ConsultationSignalMessage> expiredList = new ArrayList<>();
        expiredList.add(new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR", "{\"text\":\"old\"}", 1L));
        sigQueues.put(apptId, expiredList);

        svc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, null, "{\"text\":\"hello\"}", 0L));
        // poll as same sender -> empty (filtered by !requesterId.equals(m.senderId()))
        assertTrue(svc.pollSignals(apptId, patId, 0L).isEmpty());
        // put only expired signal into another room & purge
        UUID staleRoom = UUID.randomUUID();
        Appointment staleAppt = Appointment.builder()
                .id(staleRoom).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(staleRoom)).thenReturn(Optional.of(staleAppt));
        sigQueues.put(staleRoom, new ArrayList<>(List.of(new ConsultationSignalMessage("CHAT", patId, "PATIENT", "{}", 1L))));
        assertTrue(svc.pollSignals(staleRoom, patId, 0L).isEmpty());

        // redisTemplate present but opsForZSet() == null and monotonicTs == null branches
        StringRedisTemplate redis = mock(StringRedisTemplate.class);
        when(redis.opsForZSet()).thenReturn(null);
        when(redis.execute(any(), anyList(), any(), any())).thenReturn(null);
        ReflectionTestUtils.setField(svc, "redisTemplate", redis);
        svc.pushSignal(apptId, new ConsultationSignalMessage("TRANSCRIPT_CHUNK", docUserId, "DOCTOR", "{\"text\":\"hi\",\"speaker\":\"\",\"time\":\"\"}", 0L));
        assertNotNull(svc.getDialogueHistory(apptId, patId));
        assertEquals(1, svc.pollSignals(apptId, patId, 0L).size());
        ReflectionTestUtils.setField(svc, "redisTemplate", null);

        // endConsultation exercising buildTranscriptFromDialogue, condenseDialoguePoints (>140 chars & missing speaker), and blank clinical fields
        String longSentence = "Detailed clinical explanation of recurring migraine headaches triggered by dehydration and sleep disruption over the past fourteen days ".repeat(2);
        svc.pushSignal(apptId, new ConsultationSignalMessage("TRANSCRIPT_CHUNK", docUserId, "DOCTOR",
                "{\"speaker\":\"\",\"time\":\"\"}", 0L)); // blank text -> ignored on L749
        svc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT",
                "{\"sender\":\"\",\"text\":\"\"}", 0L)); // blank text on non-TRANSCRIPT_CHUNK L741-742
        svc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", patId, "PATIENT",
                "{\"sender\":\"Pat\",\"text\":\"" + longSentence.replace("\"", "") + "\"}", 0L));
        svc.pushSignal(apptId, new ConsultationSignalMessage("CHAT", docUserId, "DOCTOR",
                "bad-json-line-for-fallback", 0L));

        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(
                ConsultationSession.builder().id(UUID.randomUUID()).appointmentId(apptId).roomId("r1")
                        .status(ConsultationSessionStatus.WAITING).build()));
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(videoAppt)).thenReturn(Optional.of(videoAppt));
        assertNotNull(svc.endConsultation(apptId, docUserId, new ConsultationEndRequest("  ", null, "  ", null, "  ")));

        // Direct private helpers for zero-blank branches in deterministic summary
        String comm = ReflectionTestUtils.invokeMethod(svc, "buildDeterministicCommunicationSummary",
                "Pat", "Dr. A", "Checkup", "BP normal", "Rest", "Paracetamol", "7 days", "Plain note without speaker");
        assertTrue(comm.contains("Follow-up plan"));
    }

    @Test
    void coversPatientHistorySummaryServiceRemainingBranches() {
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

        UUID apptId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        when(apptRepo.findById(apptId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.getPreVisitSummary(docUserId, apptId));

        UUID patId = UUID.randomUUID();
        UUID docId1 = UUID.randomUUID();
        UUID slotNullTimeId = UUID.randomUUID();
        UUID prev1Id = UUID.randomUUID();
        UUID prev2Id = UUID.randomUUID();
        UUID assessLinkedId = UUID.randomUUID();

        Appointment current = Appointment.builder()
                .id(apptId).patientId(patId).doctorId(docId1).assessmentId(assessLinkedId)
                .status(AppointmentStatus.BOOKED).build();
        Appointment prev1 = Appointment.builder()
                .id(prev1Id).patientId(patId).doctorId(UUID.randomUUID()).slotId(slotNullTimeId)
                .consultationType(null).status(null).chiefComplaint(" ").build();
        prev1.setCreatedAt(null);
        Appointment prev2 = Appointment.builder()
                .id(prev2Id).patientId(patId).doctorId(docId1).slotId(null)
                .consultationType(ConsultationType.IN_PERSON).status(AppointmentStatus.COMPLETED)
                .chiefComplaint("Fever").build();
        prev2.setCreatedAt(OffsetDateTime.now().minusDays(10));

        when(apptRepo.findById(apptId)).thenReturn(Optional.of(current));
        when(docRepo.findById(docId1)).thenReturn(Optional.of(Doctor.builder().id(docId1).userId(docUserId).fullName("Doc").specialty(null).build()));
        User patient = User.builder().id(patId).fullName("Alex").gender("PREFER_NOT_TO_SAY")
                .allergies(null).conditions("   ").build();
        when(userRepo.findById(patId)).thenReturn(Optional.of(patient));
        when(apptRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(current, prev1, prev2));
        when(docRepo.findAllById(any())).thenReturn(List.of(Doctor.builder().id(docId1).fullName("Doc").specialty(null).build()));
        when(slotRepo.findAllById(any())).thenReturn(List.of(DoctorSlot.builder().id(slotNullTimeId).slotAt(null).build()));
        when(sessRepo.findByAppointmentIdIn(any())).thenReturn(List.of(
                ConsultationSession.builder().appointmentId(prev1Id).summaryDoctorAdvice("  ").build(),
                ConsultationSession.builder().appointmentId(prev2Id).summaryDoctorAdvice("Hydrate").build()));

        UUID rxId = UUID.randomUUID();
        when(rxRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(List.of(
                Prescription.builder().id(rxId).appointmentId(prev1Id).status(PrescriptionStatus.SIGNED).build()));
        when(itemRepo.findByPrescriptionIdOrderByPositionAsc(rxId)).thenReturn(List.of(
                PrescriptionItem.builder().drugName("MedA").dose(null).build(),
                PrescriptionItem.builder().drugName("MedB").dose("  ").build()));

        // > 10 triage rows + null urgency + blank symptomsJson + null createdAt
        List<TriageAssessment> triages = new ArrayList<>();
        triages.add(TriageAssessment.builder().id(UUID.randomUUID()).patientId(patId)
                .chiefComplaint(null).symptomsJson("  ").urgency(null).fever(false).chestPain(false).shortnessOfBreath(false).build());
        for (int i = 0; i < 11; i++) {
            TriageAssessment extra = TriageAssessment.builder().id(i == 5 ? assessLinkedId : UUID.randomUUID())
                    .patientId(patId).chiefComplaint("Symp" + i).symptomsJson("[\"cough\"]")
                    .urgency(Urgency.ROUTINE).build();
            extra.setCreatedAt(OffsetDateTime.now().minusDays(i));
            triages.add(extra);
        }
        when(triageRepo.findByPatientIdOrderByCreatedAtDesc(patId)).thenReturn(triages);

        // Blank aiServiceUrl -> deterministic fallback
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "  ");
        PatientHistorySummaryResponse res = svc.getPreVisitSummary(docUserId, apptId);
        assertFalse(res.aiPowered());
        assertEquals(10, res.questionnaires().size());

        // MockRestServiceServer -> AI service blank plain_language_summary fallback, then valid summary with null highlights/blank disclaimer
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        ReflectionTestUtils.setField(svc, "restClient", builder.build());
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "http://ai.local");

        server.expect(requestTo("http://ai.local/summarize-patient-history")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"plain_language_summary\":\"   \",\"key_highlights\":null,\"ai_powered\":true,\"disclaimer\":\"\"}", MediaType.APPLICATION_JSON));
        assertFalse(svc.getPreVisitSummary(docUserId, apptId).aiPowered());

        server.reset();
        server.expect(requestTo("http://ai.local/summarize-patient-history")).andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("{\"plain_language_summary\":\"Clear history brief.\",\"key_highlights\":null,\"ai_powered\":true,\"disclaimer\":\"  \"}", MediaType.APPLICATION_JSON));
        PatientHistorySummaryResponse aiRes = svc.getPreVisitSummary(docUserId, apptId);
        assertTrue(aiRes.aiPowered());
        assertTrue(aiRes.keyHighlights().isEmpty());
        server.verify();

        // Hit allergies + conditions non-blank + null age branches
        patient.setAllergies("Penicillin");
        patient.setConditions("Asthma");
        ReflectionTestUtils.setField(svc, "aiServiceUrl", "");
        PatientHistorySummaryResponse detWithAllergies = svc.getPreVisitSummary(docUserId, apptId);
        assertTrue(detWithAllergies.plainLanguageSummary().contains("Penicillin"));
    }

    @Test
    void coversAppointmentServiceRemainingBranchesAndLambdas() {
        AppointmentRepository apptRepo = mock(AppointmentRepository.class);
        DoctorRepository docRepo = mock(DoctorRepository.class);
        DoctorSlotRepository slotRepo = mock(DoctorSlotRepository.class);
        TriageAssessmentRepository triageRepo = mock(TriageAssessmentRepository.class);
        UserRepository userRepo = mock(UserRepository.class);
        FileStorageService storage = mock(FileStorageService.class);
        when(storage.getAttachmentsForAppointment(any())).thenReturn(List.of());

        AppointmentService svc = new AppointmentService(apptRepo, docRepo, slotRepo, triageRepo, userRepo, storage);
        PaymentOrderRepository poRepo = mock(PaymentOrderRepository.class);
        AppointmentWindowRepository winRepo = mock(AppointmentWindowRepository.class);
        BookingProperties props = new BookingProperties();
        props.setRequirePaidOrder(true);
        ReflectionTestUtils.setField(svc, "paymentOrderRepository", poRepo);
        ReflectionTestUtils.setField(svc, "appointmentWindowRepository", winRepo);
        ReflectionTestUtils.setField(svc, "bookingProperties", props);

        UUID patId = UUID.randomUUID();
        UUID docId = UUID.randomUUID();
        UUID docUserId = UUID.randomUUID();
        UUID slotId = UUID.randomUUID();
        UUID orderId = UUID.randomUUID();
        UUID winId = UUID.randomUUID();

        Doctor doc = Doctor.builder().id(docId).userId(docUserId).fullName("Dr. Strange").build();
        DoctorSlot slot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(4)).build();

        // book() orElseThrow lambdas + full window conflict
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, orderId)));

        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(poRepo.findById(orderId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, orderId)));

        PaymentOrder paid = PaymentOrder.builder().id(orderId).patientId(patId).status(PaymentOrder.Status.PAID).build();
        when(poRepo.findById(orderId)).thenReturn(Optional.of(paid));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, orderId)));

        UUID assessId = UUID.randomUUID();
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(slot));
        when(triageRepo.findById(assessId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class,
                () -> svc.book(patId, new BookAppointmentRequest(docId, slotId, assessId, ConsultationType.VIDEO, null, orderId)));

        AppointmentWindow fullWin = AppointmentWindow.builder().id(winId).doctorId(docId)
                .capacity(2).bookedCount(2).status(AppointmentWindowStatus.FULL).build();
        when(winRepo.findByDoctorIdAndWindowStartAndWindowEnd(any(), any(), any())).thenReturn(Optional.of(fullWin));
        when(winRepo.findForUpdate(winId)).thenReturn(Optional.of(fullWin));
        assertThrows(ConflictException.class,
                () -> svc.book(patId, new BookAppointmentRequest(docId, slotId, null, ConsultationType.VIDEO, null, orderId)));

        // patch() COMPLETE with VIDEO consultation session + OVERRIDE_URGENCY + NO_SHOW EXPIRED
        when(docRepo.findByUserId(docUserId)).thenReturn(Optional.of(doc));
        UUID apptId = UUID.randomUUID();
        Appointment booked = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).slotId(slotId)
                .consultationType(ConsultationType.VIDEO).status(AppointmentStatus.CONFIRMED)
                .urgency(Urgency.ROUTINE).chiefComplaint("Migraine").build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(booked));
        when(slotRepo.findById(slotId)).thenReturn(Optional.of(slot));

        ConsultationSessionRepository sessRepo = mock(ConsultationSessionRepository.class);
        ReflectionTestUtils.setField(svc, "consultationSessionRepository", sessRepo);
        ConsultationSession existingSess = ConsultationSession.builder()
                .appointmentId(apptId).status(ConsultationSessionStatus.IN_PROGRESS)
                .endedAt(null).summaryChiefComplaint(" ").summaryDoctorAdvice(" ").build();
        when(sessRepo.findByAppointmentId(apptId)).thenReturn(Optional.of(existingSess));
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "Take rest"));
        assertEquals(ConsultationSessionStatus.COMPLETED, existingSess.getStatus());

        booked.setStatus(AppointmentStatus.CONFIRMED);
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.COMPLETE, null, null, "  "));

        booked.setStatus(AppointmentStatus.BOOKED);
        svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.OVERRIDE_URGENCY, Urgency.URGENT, "Acute", null));

        booked.setStatus(AppointmentStatus.EXPIRED);
        assertThrows(BusinessRuleException.class,
                () -> svc.doctorAction(docUserId, apptId, new PatchAppointmentRequest(PatchAppointmentRequest.Action.NO_SHOW, null, null, null)));

        // releaseWindowSeat edge branches (bookedCount=0 & status=OPEN & below capacity)
        ReflectionTestUtils.invokeMethod(svc, "releaseWindowSeat", (Appointment) null);
        Appointment noWinAppt = Appointment.builder().id(UUID.randomUUID()).appointmentWindowId(null).build();
        ReflectionTestUtils.invokeMethod(svc, "releaseWindowSeat", noWinAppt);

        AppointmentWindow openZeroWin = AppointmentWindow.builder().id(winId).bookedCount(0).capacity(4).status(AppointmentWindowStatus.OPEN).build();
        when(winRepo.findForUpdate(winId)).thenReturn(Optional.of(openZeroWin));
        ReflectionTestUtils.invokeMethod(svc, "releaseWindowSeat", Appointment.builder().appointmentWindowId(winId).build());

        // cancel(), reschedule(), bookFollowUp() missing entities & past slot
        UUID missingId = UUID.randomUUID();
        when(apptRepo.findById(missingId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.cancel(patId, missingId));
        assertThrows(ResourceNotFoundException.class, () -> svc.reschedule(patId, missingId, UUID.randomUUID()));
        assertThrows(ResourceNotFoundException.class, () -> svc.bookFollowUp(patId, missingId, slotId, ConsultationType.VIDEO));

        booked.setStatus(AppointmentStatus.BOOKED);
        UUID otherSlot = UUID.randomUUID();
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.reschedule(patId, apptId, otherSlot));

        DoctorSlot pastSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().minusMinutes(5)).build();
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(pastSlot));
        assertThrows(BusinessRuleException.class, () -> svc.reschedule(patId, apptId, otherSlot));

        DoctorSlot futureSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().plusHours(2)).build();
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.of(futureSlot));
        when(slotRepo.findForUpdate(otherSlot)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.reschedule(patId, apptId, otherSlot));

        // bookFollowUp missing doctor and missing slot
        Appointment comp = Appointment.builder().id(apptId).patientId(patId).doctorId(docId).status(AppointmentStatus.COMPLETED).build();
        when(apptRepo.findById(apptId)).thenReturn(Optional.of(comp));
        when(docRepo.findById(docId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.bookFollowUp(patId, apptId, slotId, ConsultationType.VIDEO));

        when(docRepo.findById(docId)).thenReturn(Optional.of(doc));
        when(slotRepo.findForUpdate(slotId)).thenReturn(Optional.empty());
        assertThrows(ResourceNotFoundException.class, () -> svc.bookFollowUp(patId, apptId, slotId, ConsultationType.VIDEO));

        // get() & hydrateList() slot == null / slotAt == null / >45m past branches
        Appointment nullSlotAppt = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .slotId(UUID.randomUUID()).status(AppointmentStatus.CONFIRMED).build();
        when(apptRepo.findById(nullSlotAppt.getId())).thenReturn(Optional.of(nullSlotAppt));
        when(slotRepo.findById(nullSlotAppt.getSlotId())).thenReturn(Optional.empty());
        assertEquals(AppointmentStatus.CONFIRMED, svc.get(nullSlotAppt.getId(), patId).status());

        Appointment elapsedAppt = Appointment.builder().id(UUID.randomUUID()).patientId(patId).doctorId(docId)
                .slotId(slotId).status(AppointmentStatus.BOOKED).build();
        DoctorSlot oldSlot = DoctorSlot.builder().id(slotId).doctorId(docId).slotAt(OffsetDateTime.now().minusMinutes(90)).build();
        when(slotRepo.findAllById(any())).thenReturn(List.of(oldSlot));
        assertEquals(AppointmentStatus.EXPIRED, svc.hydrateList(List.of(elapsedAppt, nullSlotAppt)).get(0).status());
    }
}


package com.group6.healthcare.clinic.service;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.group6.healthcare.clinic.dto.TriageRequest;
import com.group6.healthcare.clinic.dto.TriageResponse;
import com.group6.healthcare.clinic.entity.TriageAssessment;
import com.group6.healthcare.clinic.entity.Urgency;
import com.group6.healthcare.clinic.repository.TriageAssessmentRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestClient;

import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.UUID;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.method;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withServerError;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class TriageServiceTest {

    private TriageAssessmentRepository repository;
    private ObjectMapper objectMapper;
    private TriageService service;
    private UUID patientId;

    @BeforeEach
    void setUp() {
        repository = mock(TriageAssessmentRepository.class);
        objectMapper = new ObjectMapper();
        service = new TriageService(repository, objectMapper);
        ReflectionTestUtils.setField(service, "aiServiceUrl", "");
        patientId = UUID.randomUUID();
        when(repository.save(any(TriageAssessment.class))).thenAnswer(inv -> {
            TriageAssessment e = inv.getArgument(0);
            if (e.getId() == null) e.setId(UUID.randomUUID());
            if (e.getCreatedAt() == null) e.setCreatedAt(OffsetDateTime.now());
            return e;
        });
    }

    @Test
    void safetyFloorUpgradesAiRoutineToEmergencyOnChestPain() {
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        service.setRestClient(builder.build());
        ReflectionTestUtils.setField(service, "aiServiceUrl", "http://ai.local/");

        server.expect(requestTo("http://ai.local/triage-assess"))
                .andExpect(method(HttpMethod.POST))
                .andRespond(withSuccess("""
                        {"urgency":"ROUTINE","rationale":"Mild ache","suggested_specialty":"General Medicine",
                         "red_flags":[],"recommended_actions":["Rest"],"confidence":0.85,"ai_powered":true}
                        """, MediaType.APPLICATION_JSON));

        TriageResponse resp = service.assess(patientId,
                new TriageRequest("Pain", List.of("chest tightness"), 1, 3, false, true, false));

        assertThat(resp.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(resp.aiPowered()).isTrue();
        assertThat(resp.confidence()).isEqualByComparingTo("0.85");
        assertThat(resp.rationale()).startsWith("[Safety upgrade from ROUTINE to EMERGENCY");
        server.verify();
    }

    @Test
    void safetyFloorHandlesShortnessOfBreathSeverePainAndKeywordsWithoutDowngradingAi() {
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        service.setRestClient(builder.build());
        ReflectionTestUtils.setField(service, "aiServiceUrl", "http://ai.local");

        // AI returns EMERGENCY with null optional fields -> floor cannot downgrade
        server.expect(requestTo("http://ai.local/triage-assess"))
                .andRespond(withSuccess("""
                        {"urgency":"EMERGENCY","rationale":null,"suggested_specialty":null,
                         "red_flags":null,"recommended_actions":null,"confidence":null,"ai_powered":null}
                        """, MediaType.APPLICATION_JSON));

        TriageResponse emg = service.assess(patientId,
                new TriageRequest("Mild", null, 0, 1, false, false, false));
        assertThat(emg.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(emg.suggestedSpecialty()).isEqualTo("General Medicine");
        assertThat(emg.aiPowered()).isFalse();
        assertThat(emg.rationale()).isEmpty();
        server.verify();
    }

    @Test
    void aiInvalidUrgencyDefaultsToRoutineUnlessSafetyFloorUpgrades() {
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        service.setRestClient(builder.build());
        ReflectionTestUtils.setField(service, "aiServiceUrl", "http://ai.local");

        server.expect(requestTo("http://ai.local/triage-assess"))
                .andRespond(withSuccess("""
                        {"urgency":"UNKNOWN_LEVEL","rationale":"Checkup","suggested_specialty":"Neurology",
                         "red_flags":["aura"],"recommended_actions":["Hydrate"],"confidence":0.75,"ai_powered":true}
                        """, MediaType.APPLICATION_JSON));

        TriageResponse resp = service.assess(patientId,
                new TriageRequest("Headache", List.of("migraine"), 3, 2, false, false, false));

        assertThat(resp.urgency()).isEqualTo(Urgency.URGENT); // durationDays >= 3 upgrades ROUTINE -> URGENT
        assertThat(resp.rationale()).startsWith("[Safety upgrade from ROUTINE to URGENT");
        server.verify();
    }

    @Test
    void aiNullResponseAndHttpErrorFallBackToDeterministicRules() {
        RestClient.Builder builder = RestClient.builder();
        MockRestServiceServer server = MockRestServiceServer.bindTo(builder).build();
        service.setRestClient(builder.build());
        ReflectionTestUtils.setField(service, "aiServiceUrl", "http://ai.local");

        server.expect(requestTo("http://ai.local/triage-assess"))
                .andRespond(withSuccess("", MediaType.APPLICATION_JSON));
        server.expect(requestTo("http://ai.local/triage-assess"))
                .andRespond(withServerError());

        // 1) null AI response body + pain >= 8 + cardiac keyword
        TriageResponse r1 = service.assess(patientId,
                new TriageRequest("Severe pain", List.of("palpitation"), 1, 8, false, false, true));
        assertThat(r1.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(r1.aiPowered()).isFalse();
        assertThat(r1.suggestedSpecialty()).isEqualTo("Cardiology");
        assertThat(r1.redFlags()).contains("Shortness of breath reported", "Severe pain (8/10)");

        // 2) HTTP 500 error + fever + skin keyword
        TriageResponse r2 = service.assess(patientId,
                new TriageRequest("Fever and rash", List.of("skin rash"), 1, 2, true, false, false));
        assertThat(r2.urgency()).isEqualTo(Urgency.URGENT);
        assertThat(r2.suggestedSpecialty()).isEqualTo("Dermatology");
        server.verify();
    }

    @Test
    void deterministicFallbackCoversAllSpecialtiesAndUrgencyBranches() {
        ReflectionTestUtils.setField(service, "aiServiceUrl", (Object) null);

        // EMERGENCY without cardiac keyword -> Emergency & Internal Medicine + chestPain + red-flag keyword
        TriageResponse emg = service.assess(patientId,
                new TriageRequest("Trauma", List.of("unconscious"), 0, 2, false, true, false));
        assertThat(emg.urgency()).isEqualTo(Urgency.EMERGENCY);
        assertThat(emg.suggestedSpecialty()).isEqualTo("Emergency & Internal Medicine");

        // URGENT via painLevel >= 5 + Neurology
        TriageResponse neuro = service.assess(patientId,
                new TriageRequest("Migraine", List.of("headache"), 1, 5, false, false, false));
        assertThat(neuro.urgency()).isEqualTo(Urgency.URGENT);
        assertThat(neuro.suggestedSpecialty()).isEqualTo("Neurology");

        // ROUTINE + Obstetrics & Gynaecology
        TriageResponse obgyn = service.assess(patientId,
                new TriageRequest("Prenatal", List.of("pregnancy check"), 1, 1, false, false, false));
        assertThat(obgyn.urgency()).isEqualTo(Urgency.ROUTINE);
        assertThat(obgyn.suggestedSpecialty()).isEqualTo("Obstetrics & Gynaecology");

        // ROUTINE + Pediatrics
        TriageResponse peds = service.assess(patientId,
                new TriageRequest("Child check", List.of("pediatric cough"), 1, 1, false, false, false));
        assertThat(peds.suggestedSpecialty()).isEqualTo("Pediatrics");

        // ROUTINE + General Medicine default
        TriageResponse gen = service.assess(patientId,
                new TriageRequest("Fatigue", List.of("tired"), 1, 1, false, false, false));
        assertThat(gen.suggestedSpecialty()).isEqualTo("General Medicine");
    }

    @Test
    void toResponseHandlesNullBlankAndMalformedJsonListsSafely() throws Exception {
        TriageAssessment blankEntity = TriageAssessment.builder()
                .id(UUID.randomUUID())
                .patientId(patientId)
                .chiefComplaint("Checkup")
                .symptomsJson("   ")
                .durationDays(1)
                .painLevel(1)
                .urgency(Urgency.ROUTINE)
                .rationale("Ok")
                .suggestedSpecialty("General Medicine")
                .aiPowered(false)
                .confidence(BigDecimal.valueOf(0.70))
                .redFlagsJson(null)
                .recommendedActionsJson("{invalid-json")
                .createdAt(OffsetDateTime.now())
                .build();

        TriageResponse resp = service.toResponse(blankEntity);
        assertThat(resp.symptoms()).isEmpty();
        assertThat(resp.redFlags()).isEmpty();
        assertThat(resp.recommendedActions()).isEmpty();

        // Also exercise JsonProcessingException catch in writeJson
        ObjectMapper failingMapper = mock(ObjectMapper.class);
        when(failingMapper.writeValueAsString(any())).thenThrow(new JsonProcessingException("boom") {});
        TriageService failingService = new TriageService(repository, failingMapper);
        ReflectionTestUtils.setField(failingService, "aiServiceUrl", "");
        TriageResponse fallbackResp = failingService.assess(patientId,
                new TriageRequest("Cough", List.of("cough"), 1, 1, false, false, false));
        assertThat(fallbackResp.urgency()).isEqualTo(Urgency.ROUTINE);
    }
}


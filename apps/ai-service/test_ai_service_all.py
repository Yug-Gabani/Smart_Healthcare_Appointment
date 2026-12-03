import json
import os
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import graph
import history_summary
import llm_factory
import main
import queue_advisor
import triage
from main import app


class LlmFactoryTests(unittest.TestCase):
    def test_extract_text_variants(self):
        self.assertEqual(llm_factory.extract_text(None), "")
        self.assertEqual(llm_factory.extract_text(object()), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=None)), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content="hello")), "hello")
        self.assertEqual(
            llm_factory.extract_text(
                SimpleNamespace(
                    content=[
                        "a",
                        {"text": "b"},
                        {"content": "c"},
                        {"text": 123},
                        {"type": "empty"},
                        SimpleNamespace(text="d"),
                        SimpleNamespace(text=123),
                        SimpleNamespace(text=""),
                    ]
                )
            ),
            "abcd",
        )
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=42)), "42")

    def test_provider_selection_and_get_llm(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(llm_factory.active_provider(), "none")
            self.assertEqual(llm_factory.active_model(), "")
            self.assertIsNone(llm_factory.get_llm())

        with patch.dict(os.environ, {"GOOGLE_API_KEY": "   ", "OPENROUTER_API_KEY": "  "}, clear=True):
            self.assertEqual(llm_factory.active_provider(), "none")
            self.assertEqual(llm_factory.active_model(), "")
            self.assertIsNone(llm_factory.get_llm())

        fake_google = types.ModuleType("langchain_google_genai")
        fake_google.ChatGoogleGenerativeAI = lambda **kw: ("google", kw)
        fake_openai = types.ModuleType("langchain_openai")
        fake_openai.ChatOpenAI = lambda **kw: ("openrouter", kw)

        with patch.dict(sys.modules, {"langchain_google_genai": fake_google, "langchain_openai": fake_openai}):
            with patch.dict(os.environ, {"GOOGLE_API_KEY": "g-key"}, clear=True):
                self.assertEqual(llm_factory.active_provider(), "google")
                self.assertEqual(llm_factory.active_model(), "gemini-2.5-flash-lite")
                tag, kw = llm_factory.get_llm()
                self.assertEqual(tag, "google")
                self.assertEqual(
                    kw,
                    {
                        "model": "gemini-2.5-flash-lite",
                        "google_api_key": "g-key",
                        "temperature": 0.1,
                        "max_output_tokens": 512,
                    },
                )

            with patch.dict(os.environ, {"GOOGLE_API_KEY": "g-key", "GOOGLE_MODEL": "custom-gem"}, clear=True):
                self.assertEqual(llm_factory.active_model(), "custom-gem")
                _, kw = llm_factory.get_llm(temperature=0.2, max_tokens=256)
                self.assertEqual(kw["model"], "custom-gem")
                self.assertEqual(kw["temperature"], 0.2)
                self.assertEqual(kw["max_output_tokens"], 256)

            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "or-key"}, clear=True):
                self.assertEqual(llm_factory.active_provider(), "openrouter")
                self.assertEqual(llm_factory.active_model(), "anthropic/claude-haiku-4.5")
                tag, kw = llm_factory.get_llm()
                self.assertEqual(tag, "openrouter")
                self.assertEqual(
                    kw,
                    {
                        "model": "anthropic/claude-haiku-4.5",
                        "openai_api_key": "or-key",
                        "openai_api_base": "https://openrouter.ai/api/v1",
                        "default_headers": {
                            "HTTP-Referer": "https://pulsecare.local",
                            "X-Title": "PulseCare",
                        },
                        "temperature": 0.1,
                        "max_tokens": 512,
                    },
                )

            with patch.dict(
                os.environ,
                {"OPENROUTER_API_KEY": "or-key", "OPENROUTER_MODEL": "custom-or"},
                clear=True,
            ):
                self.assertEqual(llm_factory.active_model(), "custom-or")
                _, kw = llm_factory.get_llm(temperature=0.3, max_tokens=128, title="TestTitle")
                self.assertEqual(kw["model"], "custom-or")
                self.assertEqual(kw["default_headers"]["X-Title"], "TestTitle")
                self.assertEqual(kw["temperature"], 0.3)
                self.assertEqual(kw["max_tokens"], 128)


class TriageModuleTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_deterministic_triage_tiers_and_specialties(self):
        emg_req = triage.TriageAssessRequest(
            chief_complaint="Crushing chest pain",
            symptoms=["stroke signs"],
            duration_days=1,
            pain_level=9,
            fever=True,
            chest_pain=True,
            shortness_of_breath=True,
        )
        res_emg = triage._deterministic_assessment(emg_req)
        self.assertEqual(res_emg.urgency, "EMERGENCY")
        self.assertEqual(res_emg.suggested_specialty, "Cardiology")

        emg_generic = triage.TriageAssessRequest(
            chief_complaint="Severe bleeding wound",
            symptoms=["unconscious"],
            duration_days=1,
            pain_level=4,
        )
        res_emg_gen = triage._deterministic_assessment(emg_generic)
        self.assertEqual(res_emg_gen.urgency, "EMERGENCY")
        self.assertEqual(res_emg_gen.suggested_specialty, "Emergency & Internal Medicine")

        urg_req = triage.TriageAssessRequest(
            chief_complaint="High fever and cough",
            symptoms=["wheezing"],
            duration_days=4,
            pain_level=6,
            fever=True,
        )
        res_urg = triage._deterministic_assessment(urg_req)
        self.assertEqual(res_urg.urgency, "URGENT")
        self.assertEqual(res_urg.suggested_specialty, "Pulmonology")

        rtn_req = triage.TriageAssessRequest(
            chief_complaint="Mild skin checkup",
            symptoms=[],
            duration_days=1,
            pain_level=1,
        )
        res_rtn = triage._deterministic_assessment(rtn_req)
        self.assertEqual(res_rtn.urgency, "ROUTINE")
        self.assertEqual(res_rtn.suggested_specialty, "Dermatology")

    def test_parse_llm_output_and_assess_paths(self):
        req = triage.TriageAssessRequest(
            chief_complaint="Headache",
            symptoms=["dizziness"],
            duration_days=2,
            pain_level=3,
        )
        fb = triage._deterministic_assessment(req)

        # Invalid JSON / unknown urgency / non-list keys / bad confidence
        self.assertFalse(triage._parse_llm_output("not json", fb).ai_powered)
        weird = triage._parse_llm_output(
            '```json\n{"urgency":"INVALID","red_flags":"oops","recommended_actions":["Hydrate"],"confidence":"nan"}\n```',
            fb,
        )
        self.assertTrue(weird.ai_powered)
        self.assertEqual(weird.urgency, fb.urgency)
        self.assertEqual(weird.recommended_actions, ["Hydrate"])

        # get_llm None fallback
        with patch.object(triage, "_factory_get_llm", return_value=None):
            res = triage.assess_triage(req)
            self.assertFalse(res.ai_powered)

        # Empty LLM response -> fallback & confidence=None -> TypeError fallback
        self.assertEqual(triage._parse_llm_output('{"confidence": null}', fb).confidence, fb.confidence)
        with patch.object(triage, "_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="   "))):
            res = triage.assess_triage(req)
            self.assertFalse(res.ai_powered)

        # Non-JSON LLM response -> fallback logging branch
        with patch.object(triage, "_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="plain prose"))):
            res = triage.assess_triage(req)
            self.assertFalse(res.ai_powered)

        # Valid LLM JSON via endpoint
        valid_json = json.dumps({
            "urgency": "URGENT",
            "rationale": "Moderate persistent headache.",
            "suggested_specialty": "Neurology",
            "red_flags": ["Sudden vision change"],
            "recommended_actions": ["Schedule same-day evaluation"],
            "confidence": 0.88,
        })
        with patch.object(triage, "_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=valid_json))):
            http_resp = self.client.post(
                "/triage-assess",
                json={
                    "chief_complaint": "Headache",
                    "symptoms": ["dizziness"],
                    "duration_days": 2,
                    "pain_level": 3,
                },
            )
            self.assertEqual(http_resp.status_code, 200)
            self.assertTrue(http_resp.json()["ai_powered"])
            self.assertEqual(http_resp.json()["urgency"], "URGENT")

        # LLM exception -> fallback
        def boom(_):
            raise RuntimeError("triage failure")

        with patch.object(triage, "_get_llm", return_value=RunnableLambda(boom)):
            res = triage.assess_triage(req)
            self.assertFalse(res.ai_powered)


class QueueAdvisorTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_empty_queue_and_fallback_tiers(self):
        http_empty = self.client.post("/queue-advisor", json={"doctor_name": "Dr. Rao", "queue": []})
        self.assertEqual(http_empty.status_code, 200)
        self.assertEqual(http_empty.json()["suggested_order_ids"], [])
        self.assertEqual(queue_advisor.analyze_doctor_queue([]).suggested_order_ids, [])

        q_items = [
            queue_advisor.QueuePatientItem(id="1", patient_id="P1", patient_name="Alice", chief_complaint="Mild check", urgency="RTN"),
            queue_advisor.QueuePatientItem(id="2", patient_id="P2", patient_name="Bob", chief_complaint="Fever 102", urgency="URG"),
            queue_advisor.QueuePatientItem(id="3", patient_id="P3", patient_name="Cara", chief_complaint="Chest pain acute", urgency="EMG"),
        ]
        with patch.object(queue_advisor, "get_llm", return_value=None):
            res = queue_advisor.analyze_doctor_queue(q_items, "Dr. Rao")
            self.assertEqual(res.suggested_order_ids[0], "3")
            self.assertEqual(res.emergency_count, 1)
            self.assertEqual(res.urgent_count, 1)
            self.assertEqual(res.routine_count, 1)

        # Urgent only + Routine only fallback formatting
        urg_only = [q_items[1], q_items[0]]
        urg_res = queue_advisor.fallback_clinical_triage(urg_only, "Dr. Rao")
        self.assertEqual(urg_res.suggested_order_ids[0], "2")

        rtn_only = [q_items[0]]
        rtn_res = queue_advisor.fallback_clinical_triage(rtn_only, "Dr. Rao")
        self.assertIn("stable", rtn_res.overall_assessment)

        two_emg = [
            q_items[2],
            queue_advisor.QueuePatientItem(id="4", patient_id="P4", patient_name="Dan", chief_complaint="Severe stroke", urgency="EMG"),
        ]
        two_emg_res = queue_advisor.fallback_clinical_triage(two_emg, "Dr. Rao")
        self.assertEqual(two_emg_res.emergency_count, 2)

    def test_queue_advisor_llm_success_fences_and_exception(self):
        items = [
            {"id": "1", "patient_id": "P1", "patient_name": "Alice", "chief_complaint": "Cough", "urgency": "RTN"},
            {"id": "2", "patient_id": "P2", "patient_name": "Bob", "chief_complaint": "Dyspnea", "urgency": "EMG"},
        ]
        fenced_json = '```json\n{"overall_assessment":"1 emergency","priority_recommendation":"See Bob first","suggested_order_ids":["2","invalid"],"clinical_alerts":["Alert Bob"]}\n```'
        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=fenced_json))):
            resp = self.client.post("/queue-advisor", json={"doctor_name": "Dr. Rao", "queue": items})
            self.assertEqual(resp.status_code, 200)
            direct_q = queue_advisor.analyze_doctor_queue([queue_advisor.QueuePatientItem(**x) for x in items], "Dr. Rao")
            self.assertEqual(direct_q.suggested_order_ids, ["2", "1"])

        generic_fenced = '```\n{"overall_assessment":"OK","priority_recommendation":"Normal","suggested_order_ids":["1","2"],"clinical_alerts":[]}\n```'
        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=generic_fenced))):
            res = queue_advisor.analyze_doctor_queue([queue_advisor.QueuePatientItem(**x) for x in items])
            self.assertEqual(res.suggested_order_ids, ["1", "2"])

        plain_json = '{"overall_assessment":"OK","priority_recommendation":"Normal","suggested_order_ids":["1","2"],"clinical_alerts":[]}'
        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=plain_json))):
            res = queue_advisor.analyze_doctor_queue([queue_advisor.QueuePatientItem(**x) for x in items])
            self.assertEqual(res.suggested_order_ids, ["1", "2"])

        def boom(_):
            raise RuntimeError("queue error")

        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(boom)):
            res = queue_advisor.analyze_doctor_queue([queue_advisor.QueuePatientItem(**x) for x in items])
            self.assertEqual(res.suggested_order_ids[0], "2")


class HistorySummaryTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_history_fallback_and_llm_paths(self):
        full_payload = {
            "patient_name": "Rohan Shah",
            "patient_age": 42,
            "patient_gender": "MALE",
            "blood_group": "O+",
            "allergies": "Penicillin",
            "conditions": "Hypertension",
            "current_complaint": "Follow-up BP",
            "past_visits": [
                {
                    "date": "2026-11-15",
                    "doctor_name": "Dr. Sen",
                    "specialty": "Cardiology",
                    "consultation_type": "VIDEO",
                    "status": "COMPLETED",
                    "chief_complaint": "BP check",
                    "notes": "Low salt",
                    "summary_advice": "Continue Amlodipine",
                    "prescribed_medications": ["Amlodipine 5mg"],
                }
            ],
            "questionnaires": [
                {
                    "date": "2026-11-30",
                    "chief_complaint": "Chest pressure",
                    "symptoms": ["dizziness"],
                    "duration_days": 2,
                    "pain_level": 6,
                    "fever": True,
                    "chest_pain": True,
                    "shortness_of_breath": True,
                    "urgency": "EMERGENCY",
                }
            ],
        }
        with patch.object(history_summary, "_factory_get_llm", return_value=None):
            r = self.client.post("/summarize-patient-history", json=full_payload)
            self.assertEqual(r.status_code, 200)
            direct_fb = history_summary.summarize_patient_history(history_summary.PatientHistorySummaryRequest(**full_payload))
            self.assertFalse(direct_fb.ai_powered)
            self.assertIn("Penicillin", direct_fb.plain_language_summary)

        # Empty patient history fallback
        empty_fb = history_summary.fallback_summary(
            history_summary.PatientHistorySummaryRequest(patient_name="Anon", patient_gender="PREFER_NOT_TO_SAY")
        )
        self.assertIn("no prior visits", empty_fb.plain_language_summary)

        # Past visit with no medications + questionnaire with all boolean flags False
        no_flags_fb = history_summary.fallback_summary(
            history_summary.PatientHistorySummaryRequest(
                patient_name="Sia",
                past_visits=[
                    {"date": "2026-11-01", "doctor_name": "Dr. X", "specialty": "General", "status": "COMPLETED", "chief_complaint": "Check", "prescribed_medications": []}
                ],
                questionnaires=[
                    {"chief_complaint": "Check", "duration_days": 1, "pain_level": 1, "fever": False, "chest_pain": False, "shortness_of_breath": False, "urgency": "ROUTINE"}
                ],
            )
        )
        self.assertNotIn("Flagged symptoms", no_flags_fb.plain_language_summary)

        # Valid LLM JSON (both via HTTP and direct) + empty visits/questionnaires
        llm_ok = RunnableLambda(lambda _: AIMessage(content='{"plain_language_summary":"Stable patient.","key_highlights":["BP controlled"]}'))
        with patch.object(history_summary, "_factory_get_llm", return_value=llm_ok):
            r = self.client.post("/summarize-patient-history", json=full_payload)
            self.assertEqual(r.status_code, 200)
            direct_ai = history_summary.summarize_patient_history(history_summary.PatientHistorySummaryRequest(patient_name="Min"))
            self.assertTrue(direct_ai.ai_powered)

        # LLM non-JSON & empty summary -> fallback
        with patch.object(history_summary, "_factory_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="bad text"))):
            res = history_summary.summarize_patient_history(history_summary.PatientHistorySummaryRequest(**full_payload))
            self.assertFalse(res.ai_powered)

        with patch.object(history_summary, "_factory_get_llm", return_value=RunnableLambda(lambda _: AIMessage(content='{"plain_language_summary":""}'))):
            res = history_summary.summarize_patient_history(history_summary.PatientHistorySummaryRequest(**full_payload))
            self.assertFalse(res.ai_powered)


class MainAndGraphEdgeTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health_and_endpoint_error_branches(self):
        from fastapi import HTTPException

        h = self.client.get("/health")
        self.assertEqual(h.status_code, 200)
        self.assertEqual(main.health_check()["status"], "healthy")

        with patch.object(graph, "get_llm", return_value=None):
            ok_sum = main.summarize_consultation(main.ConsultationSummaryRequest(transcript="[10:00] Pat (PATIENT): Fever."))
            self.assertEqual(ok_sum.safety_disclaimer, graph.SAFETY_DISCLAIMER)
        self.assertEqual(main.queue_advisor(main.QueueAdvisorRequest(queue=[])).suggested_order_ids, [])
        with patch.object(triage, "_factory_get_llm", return_value=None):
            self.assertEqual(main.triage_assess(triage.TriageAssessRequest(chief_complaint="rash", duration_days=1, pain_level=1)).urgency, "ROUTINE")
        with patch.object(history_summary, "_factory_get_llm", return_value=None):
            self.assertEqual(main.summarize_patient_history_endpoint(history_summary.PatientHistorySummaryRequest()).ai_powered, False)

        with patch.object(main.consultation_graph, "invoke", side_effect=RuntimeError("gfail")):
            self.assertEqual(self.client.post("/summarize-consultation", json={}).status_code, 500)
            with self.assertRaises(HTTPException):
                main.summarize_consultation(main.ConsultationSummaryRequest())
        with patch.object(main, "analyze_doctor_queue", side_effect=RuntimeError("qfail")):
            self.assertEqual(self.client.post("/queue-advisor", json={"queue": []}).status_code, 500)
            with self.assertRaises(HTTPException):
                main.queue_advisor(main.QueueAdvisorRequest(queue=[]))
        with patch.object(main, "assess_triage", side_effect=RuntimeError("tfail")):
            with self.assertRaises(HTTPException):
                main.triage_assess(triage.TriageAssessRequest(chief_complaint="x", duration_days=1, pain_level=1))
        with patch.object(main, "summarize_patient_history", side_effect=RuntimeError("hfail")):
            with self.assertRaises(HTTPException):
                main.summarize_patient_history_endpoint(history_summary.PatientHistorySummaryRequest())

    def test_graph_helpers_labeled_fallback_and_medium_llm_condense(self):
        # _extract_llm_text & _split_transcript_chunks long line + _parse_bullets
        self.assertEqual(graph._extract_llm_text(None), "")
        self.assertEqual(graph._extract_llm_text("  hi "), "hi")
        self.assertEqual(graph._extract_llm_text(AIMessage(content=" ok ")), "ok")
        self.assertEqual(graph._split_transcript_chunks(""), [])
        long_word_line = ("word " * 120).strip() + "\nnext line"
        chunks = graph._split_transcript_chunks(long_word_line, max_chars=80)
        self.assertGreater(len(chunks), 2)
        bullets = graph._parse_bullets("- First\n* Second\n```\n2. First\n• Third", max_points=3)
        self.assertEqual(bullets, ["First", "Second", "Third"])
        self.assertEqual(graph._format_turn({"time": "09:00", "speaker": "", "role": "", "text": "Untagged"}), "[09:00] Untagged")
        self.assertEqual(graph._extractive_condense("")[0], "")

        # _parse_summary_response: None, bad JSON + labeled text fallback
        st: graph.ConsultationState = {
            "patient_name": "P", "doctor_name": "D", "chief_complaint": "Fever",
            "transcript": "", "doctor_notes": "", "clinician_observations": "",
            "clinician_prescribed_actions": "", "clinician_follow_up": "",
            "cleaned_transcript": "", "condensed_transcript": "", "key_points": ["K1"],
            "needs_ai_synthesis": True, "communication_summary": None, "observations": None,
            "doctor_advice": None, "prescribed_actions": None, "follow_up": None, "safety_disclaimer": None,
        }
        self.assertIsNone(graph._parse_summary_response("", st))
        self.assertIsNone(graph._parse_summary_response("{invalid json}", st))
        self.assertIsNone(graph._parse_summary_response("completely unstructured prose", st))

        # Edge cases on nodes directly
        self.assertEqual(graph.map_reduce_condense_transcript({"cleaned_transcript": ""})["key_points"], [])
        self.assertEqual(graph.condense_transcript({"cleaned_transcript": ""})["key_points"], [])
        with patch.object(graph, "get_llm", return_value=None):
            mr_fb = graph.map_reduce_condense_transcript({"cleaned_transcript": "[10:00] Pat (PATIENT): Fever 101°F."})
            self.assertEqual(len(mr_fb["key_points"]), 1)

        # Direct get_llm(), empty prompt & unverified vitals check
        with patch.dict(os.environ, {"GOOGLE_API_KEY": "", "OPENROUTER_API_KEY": ""}, clear=False):
            self.assertIsNone(graph.get_llm())
        self.assertFalse(graph._contains_unverified_vitals("", ""))
        self.assertFalse(graph._contains_unverified_vitals("BP 120/80 mmHg", "BP 120/80 mmHg"))
        self.assertTrue(graph._contains_unverified_vitals("BP 190/110 mmHg", "No vitals"))

        # Transcript normalization: unlabeled line, punctuation burst merge, consecutive empty skip, filler strip, timeless stutter extension
        clean_res = graph.clean_and_normalize_transcript({
            "transcript": "[10:00] Pat (PATIENT): ...\num\nUnstructured opening line.\n[10:01] Pat (PATIENT): Mild cough.\n[10:01] Pat (PATIENT): Started yesterday\n[10:01] Pat (PATIENT): Worse at night\n[10:02] Doc (DOCTOR): Fever 101?\nDoc (DOCTOR): Take warm\nDoc (DOCTOR): Take warm water",
        })
        self.assertIn("Unstructured opening line", clean_res["cleaned_transcript"])
        self.assertIn("Worse at night", clean_res["cleaned_transcript"])
        self.assertIn("Take warm water", clean_res["cleaned_transcript"])
        ext_plain, _ = graph._extractive_condense("Ok noted.\n[10:00] Doc (DOCTOR): Rest well.")
        self.assertIn("Ok noted.", ext_plain)
        self.assertIn("DOCTOR", ext_plain)
        short_cond = graph.condense_transcript({"cleaned_transcript": "[10:00] Pat (PATIENT): Mild cough."})
        self.assertGreaterEqual(len(short_cond["key_points"]), 1)

        # Direct graph invoke through skip_empty, condense, map_reduce, synthesis, guardrails
        with patch.object(graph, "get_llm", return_value=None):
            empty_out = graph.consultation_graph.invoke({**st, "needs_ai_synthesis": False})
            self.assertEqual(empty_out["observations"], "")
            short_out = graph.consultation_graph.invoke({
                **st,
                "transcript": "[10:00] Pat (PATIENT): Cough.\n[10:01] Doc (DOCTOR): Rest.",
                "doctor_notes": "Warm fluids",
                "clinician_observations": "Afebrile",
                "clinician_prescribed_actions": "Syrup",
                "clinician_follow_up": "Review in 3d",
            })
            self.assertEqual(short_out["observations"], "Afebrile")
            self.assertEqual(short_out["follow_up"], "Review in 3d")
            self.assertEqual(graph.synthesize_clinical_summary({**st, "needs_ai_synthesis": False})["observations"], "")

        # Multi-line chunk flush + empty line skipping + duplicate line + blank comm summary guardrail
        multi_para = ("A" * 50) + "\n\n" + ("B" * 50) + "\n" + ("C" * 50)
        self.assertGreaterEqual(len(graph._split_transcript_chunks(multi_para, max_chars=80)), 2)
        parsed_blank = graph._parse_transcript_turns("hello world\n\nhello world\nHow are you?")
        self.assertGreaterEqual(len(parsed_blank), 2)
        ext_dup, _ = graph._extractive_condense("same symptom?\n\nsame symptom?")
        self.assertEqual(ext_dup.count("same symptom?"), 1)
        empty_comm_guard = graph.verify_and_enforce_guardrails({**st, "communication_summary": "", "cleaned_transcript": ""})
        self.assertIn("conducted between P and D", empty_comm_guard["communication_summary"])

        # Successful single-pass condense, map-reduce, and JSON synthesis with hallucinated vitals scrub
        med_text = "\n".join(f"[10:{i:02d}] Pat (PATIENT): Persistent cough day {i} with fatigue." for i in range(15))
        ok_condense_llm = RunnableLambda(lambda _: AIMessage(content="- Cough for 4 days\n- Normal oxygen"))
        with patch.object(graph, "get_llm", return_value=ok_condense_llm):
            mr_single = graph.map_reduce_condense_transcript({"cleaned_transcript": med_text})
            self.assertEqual(mr_single["key_points"], ["Cough for 4 days", "Normal oxygen"])

            long_text = "\n".join(f"[10:{i%60:02d}] Pat (PATIENT): Chest discomfort symptom #{i}." for i in range(80))
            self.assertEqual(graph.route_transcript_compression({"cleaned_transcript": long_text}), "map_reduce_condense")
            self.assertEqual(graph.route_transcript_compression({"cleaned_transcript": ""}), "skip_empty")
            self.assertEqual(graph.route_transcript_compression({"cleaned_transcript": "short"}), "direct_synthesis")
            mr_full = graph.map_reduce_condense_transcript({"cleaned_transcript": long_text})
            self.assertEqual(mr_full["key_points"], ["Cough for 4 days", "Normal oxygen"])

        # Valid JSON synthesis + empty/fallback merge + guardrail vitals scrub
        json_syn_llm = RunnableLambda(lambda _: AIMessage(
            content=json.dumps({
                "communication_summary": "Patient evaluated for fever.",
                "key_points": ["Fever 3 days"],
                "observations": "BP 180/110 mmHg elevated",
                "doctor_advice": "Hydrate",
                "prescribed_actions": [],
                "follow_up": "",
            })
        ))
        with patch.object(graph, "get_llm", return_value=json_syn_llm):
            syn_ok = graph.synthesize_clinical_summary({**st, "cleaned_transcript": "Pat (PATIENT): Fever."})
            self.assertEqual(syn_ok["doctor_advice"], "Hydrate")
            guarded = graph.verify_and_enforce_guardrails({
                **st,
                **syn_ok,
                "cleaned_transcript": "Pat (PATIENT): Fever.",
            })
            self.assertNotIn("180/110", guarded["observations"])
            self.assertNotIn("Key Takeaways:", guarded["communication_summary"])
            syn_long = graph.synthesize_clinical_summary({
                **st,
                "cleaned_transcript": "X" * (graph.LONG_TRANSCRIPT_CHAR_THRESHOLD + 50),
                "condensed_transcript": "- Chest discomfort",
            })
            self.assertEqual(syn_long["doctor_advice"], "Hydrate")

        # Schema validator sentinel normalization & non-string item rejection
        validated_sentinel = graph.ClinicalSummaryLLMOutput(
            communication_summary="Summary.",
            key_points=["Point 1"],
            observations="NONE_PREFILLED",
            doctor_advice="NONE_PREFILLED",
            prescribed_actions=["NONE_PREFILLED"],
            follow_up="NONE_PREFILLED",
        )
        self.assertEqual(validated_sentinel.observations, "")
        with self.assertRaises(Exception):
            graph.ClinicalSummaryLLMOutput(
                communication_summary="Summary.",
                key_points=[123],
                observations="",
                doctor_advice="",
                prescribed_actions=[],
                follow_up="",
            )

        # Empty bullets from condense LLM -> extractive fallback
        with patch.object(graph, "get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=""))):
            cond_empty = graph.condense_transcript({"cleaned_transcript": med_text})
            self.assertGreaterEqual(len(cond_empty["key_points"]), 1)

        # LLM exception in condense & synthesize + map_reduce failure fallback
        def fail_fn(_):
            raise RuntimeError("boom")

        failing = RunnableLambda(fail_fn)
        with patch.object(graph, "get_llm", return_value=failing):
            self.assertGreaterEqual(len(graph.condense_transcript({"cleaned_transcript": med_text})["key_points"]), 1)
            long_text = "\n".join(f"[10:{i%60:02d}] Pat (PATIENT): Chest discomfort symptom #{i}." for i in range(80))
            self.assertGreaterEqual(len(graph.map_reduce_condense_transcript({"cleaned_transcript": long_text})["key_points"]), 1)
            syn_err = graph.synthesize_clinical_summary({**st, "cleaned_transcript": "Pat (PATIENT): Fever."})
            self.assertIn("Video telehealth consultation", syn_err["communication_summary"])

        # Bad/empty LLM output on map_reduce (empty map batch, unparseable synthesis, unparseable reduce bullets)
        with patch.object(graph, "get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="no json or labels"))):
            syn_bad = graph.synthesize_clinical_summary({**st, "cleaned_transcript": "Pat (PATIENT): Fever."})
            self.assertIn("Video telehealth consultation", syn_bad["communication_summary"])
            long_text = "\n".join(f"[10:{i%60:02d}] Pat (PATIENT): Fever symptom line {i}." for i in range(80))
            mr_empty_reduce = graph.map_reduce_condense_transcript({"cleaned_transcript": long_text})
            self.assertGreaterEqual(len(mr_empty_reduce["key_points"]), 1)

        with patch.object(graph, "get_llm", return_value=RunnableLambda(lambda _: AIMessage(content=""))):
            long_text = "\n".join(f"[10:{i%60:02d}] Pat (PATIENT): Fever symptom line {i}." for i in range(80))
            mr_empty_map = graph.map_reduce_condense_transcript({"cleaned_transcript": long_text})
            self.assertGreaterEqual(len(mr_empty_map["key_points"]), 1)

        with patch.object(graph, "get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="```"))):
            long_text = "\n".join(f"[10:{i%60:02d}] Pat (PATIENT): Fever symptom line {i}." for i in range(80))
            mr_bad_reduce = graph.map_reduce_condense_transcript({"cleaned_transcript": long_text})
            self.assertGreaterEqual(len(mr_bad_reduce["key_points"]), 1)

        with patch.object(graph, "get_llm", return_value=None):
            cond_nollm = graph.condense_transcript({"cleaned_transcript": med_text})
            self.assertGreaterEqual(len(cond_nollm["key_points"]), 1)

        # Missing/cleaned transcript guardrails & empty key_points condensation & non-list key_points rejected
        parsed_nonlist = graph._parse_summary_response('{"communication_summary":"ok","key_points":"bad"}', st)
        self.assertIsNone(parsed_nonlist)
        clean_only_spaces = graph.clean_and_normalize_transcript({"transcript": "[10:00] Pat (PATIENT): ...\num"})
        self.assertEqual(clean_only_spaces["cleaned_transcript"], "")
        syn_obs = graph._deterministic_synthesis({**st, "doctor_notes": "Drink water"})
        self.assertIn("Drink water", syn_obs["observations"])
        guard = graph.verify_and_enforce_guardrails({**st, "communication_summary": "```json\n```", "cleaned_transcript": "cough"})
        self.assertTrue(guard["condensed_transcript"].startswith("- K1"))
        guard_blank_vital = graph.verify_and_enforce_guardrails({**st, "observations": "BP 180/110 mmHg", "cleaned_transcript": ""})
        self.assertEqual(guard_blank_vital["observations"], "")

    def test_main_entrypoint_invokes_uvicorn(self):
        import runpy
        fake_uv = types.ModuleType("uvicorn")
        called = []
        fake_uv.run = lambda *a, **kw: called.append((a, kw))
        with patch.dict(sys.modules, {"uvicorn": fake_uv}):
            runpy.run_path(os.path.join(os.path.dirname(__file__), "main.py"), run_name="__main__")
        self.assertEqual(len(called), 1)


class ChatbotTests(unittest.TestCase):
    def test_chatbot_helpers_live_context_llm_and_endpoints(self):
        import asyncio
        import chatbot
        from langchain_core.runnables import RunnableLambda
        from starlette.requests import Request as StarletteRequest

        # Direct graph builder invocation
        built = graph.build_consultation_summary_graph()
        out_built = built.invoke({"transcript": "[10:00] Dr. A (DOCTOR): Checkup.\n[10:01] Pat (PATIENT): Mild cough."})
        self.assertIn("observations", out_built)

        # Reset state
        chatbot._sessions.clear()
        chatbot._feedback_log.clear()

        # _next_message_id increments strictly by 1
        id1 = chatbot._next_message_id()
        id2 = chatbot._next_message_id()
        self.assertEqual(id2, id1 + 1)

        # Session LRU eviction when >= _MAX_SESSIONS
        orig_max = chatbot._MAX_SESSIONS
        try:
            chatbot._MAX_SESSIONS = 2
            sid1, _ = chatbot._get_or_create_session("s1")
            chatbot._get_or_create_session("s2")
            chatbot._get_or_create_session(sid1)  # move_to_end
            sid_rand, _ = chatbot._get_or_create_session("   ")    # whitespace -> auto-uuid & pop oldest ('s2')
            self.assertTrue(len(sid_rand) > 0)
            self.assertNotIn("s2", chatbot._sessions)
        finally:
            chatbot._MAX_SESSIONS = orig_max
            chatbot._sessions.clear()

        # _extract_specialty_hint coverage for all stems
        for q_text, expected_spec in [
            ("Need a cardio check", "Cardiology"),
            ("Need a heart specialist", "Cardiology"),
            ("derma consult", "Dermatology"),
            ("skin rash", "Dermatology"),
            ("neuro consult", "Neurology"),
            ("ortho doctor", "Orthopedics"),
            ("bone pain", "Orthopedics"),
            ("pediat visit", "Pediatrics"),
            ("child fever", "Pediatrics"),
            ("psych consult", "Psychiatry"),
            ("mental health", "Psychiatry"),
            ("ent doctor", "ENT"),
            ("ear pain", "ENT"),
            ("gynec consult", "Gynecology"),
            ("ophthalm check", "Ophthalmology"),
            ("eye check", "Ophthalmology"),
            ("general doctor", "General Medicine"),
        ]:
            self.assertEqual(chatbot._extract_specialty_hint(q_text), expected_spec)
        self.assertIsNone(chatbot._extract_specialty_hint("hello greeting without specialty"))

        # _fetch_backend_json: 200 wrapped/raw, non-200, and exception + URL/headers/timeout checks
        captured_calls = []

        class _FakeResp:
            def __init__(self, code, payload):
                self.status_code = code
                self._payload = payload

            def json(self):
                return self._payload

        class _FakeClient:
            def __init__(self, res, timeout=None):
                self._res = res
                self._timeout = timeout

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def get(self, url, headers=None):
                captured_calls.append((url, headers, self._timeout))
                if isinstance(self._res, Exception):
                    raise self._res
                return self._res

        with patch.object(chatbot.httpx, "Client", side_effect=lambda timeout=None: _FakeClient(_FakeResp(200, {"data": [{"a": 1}]}), timeout=timeout)):
            self.assertEqual(chatbot._fetch_backend_json("/ok", auth_header="Bearer tok"), [{"a": 1}])
            self.assertEqual(captured_calls[-1], (f"{chatbot.BACKEND_URL}/ok", {"Authorization": "Bearer tok"}, 4.0))
        with patch.object(chatbot.httpx, "Client", side_effect=lambda timeout=None: _FakeClient(_FakeResp(200, [1, 2]), timeout=timeout)):
            self.assertEqual(chatbot._fetch_backend_json("/raw"), [1, 2])
            self.assertEqual(captured_calls[-1], (f"{chatbot.BACKEND_URL}/raw", {}, 4.0))
        with patch.object(chatbot.httpx, "Client", side_effect=lambda timeout=None: _FakeClient(_FakeResp(500, {}), timeout=timeout)):
            self.assertIsNone(chatbot._fetch_backend_json("/err"))
        with patch.object(chatbot.httpx, "Client", side_effect=lambda timeout=None: _FakeClient(RuntimeError("net err"), timeout=timeout)):
            self.assertIsNone(chatbot._fetch_backend_json("/exc"))

        # _build_live_db_context: doctors (with & without hint), hospitals, pharmacy, my appointments + unavailable
        def fake_fetch(path, auth_header=None):
            if path.startswith("/api/v1/doctors"):
                return [
                    {"fullName": "Dr A", "specialty": "Cardiology", "hospital": "City", "consultationFee": 500, "rating": 4.9, "openSlotCount": 3},
                    {"fullName": "Dr B", "specialty": "Dermatology", "hospital": None, "consultationFee": None, "openSlotCount": 0},
                ]
            if path.startswith("/api/v1/hospitals"):
                return {"content": [{"name": "Apollo", "city": "Ahmedabad", "state": "GJ"}]}
            if path.startswith("/api/v1/pharmacy"):
                return [{"name": "Paracetamol", "price": 25, "stockQuantity": 40}]
            if path.startswith("/api/v1/appointments"):
                return [{"doctorName": "Dr A", "doctorSpecialty": "Cardiology", "status": "CONFIRMED", "slotAt": "2026-12-03"}]
            return None

        with patch.object(chatbot, "_fetch_backend_json", side_effect=fake_fetch):
            ctx, cites = chatbot._build_live_db_context(
                "Find heart doctor hospital medicine price and my upcoming appointment", auth_header="Bearer jwt"
            )
            self.assertIn("LIVE DOCTORS DATABASE", ctx)
            self.assertIn("Doctors matching 'Cardiology': 1", ctx)
            self.assertIn("LIVE HOSPITALS DATABASE", ctx)
            self.assertIn("LIVE PHARMACY CATALOG", ctx)
            self.assertIn("YOUR LIVE APPOINTMENTS", ctx)
            self.assertEqual(len(cites), 4)

            ctx_all, _ = chatbot._build_live_db_context("How many registered doctors?", auth_header=None)
            self.assertIn("Dr B", ctx_all)

        with patch.object(chatbot, "_fetch_backend_json", return_value=None):
            ctx_down, cites_down = chatbot._build_live_db_context("Find doctors available", auth_header=None)
            self.assertIn("Temporarily unavailable", ctx_down)
            self.assertEqual(cites_down, [])

            # Empty hospitals list + non-list appointments response
            ctx_empty_hosp, _ = chatbot._build_live_db_context("hospital location and my upcoming appointment", auth_header="Bearer jwt")
            self.assertNotIn("LIVE HOSPITALS DATABASE", ctx_empty_hosp)
            self.assertNotIn("YOUR LIVE APPOINTMENTS", ctx_empty_hosp)

        # _suggest_actions
        self.assertEqual(chatbot._suggest_actions("record report", False), ["Open Medical Records"])
        self.assertEqual(chatbot._suggest_actions("hello", False), ["Find Doctors", "Book a Visit"])
        self.assertEqual(chatbot._suggest_actions("chest pain", True), ["Call emergency services (112 / 911)", "Go to nearest ER"])

        # _generate_reply: emergency, LLM ok (with history + live_context + kb_context), LLM fails -> fallback, general fallback
        msg, cites, route, is_emg, _ = chatbot._generate_reply("I have chest pain", [])
        self.assertTrue(is_emg)
        self.assertEqual(route, "emergency")

        with patch.object(chatbot, "_build_live_db_context", return_value=("LIVE DOCTORS DATABASE:\nDr A", [chatbot.Citation(title="T", section="S")])), \
             patch.object(chatbot, "get_llm", return_value=RunnableLambda(lambda msgs: AIMessage(content="Live grounded answer"))):
            msg, cites, route, is_emg, _ = chatbot._generate_reply(
                "book doctor",
                [{"role": "user", "content": "hi"}, {"role": "assistant", "content": "hello"}],
                auth_header=None,
            )
            self.assertEqual(msg, "Live grounded answer")
            self.assertEqual(route, "live_db")

        def boom_llm(_):
            raise RuntimeError("llm down")

        with patch.object(chatbot, "_build_live_db_context", return_value=("LIVE DOCTORS DATABASE:\nDr A", [chatbot.Citation(title="T", section="S")])), \
             patch.object(chatbot, "get_llm", return_value=RunnableLambda(boom_llm)):
            msg, _, route, _, _ = chatbot._generate_reply("doctor", [])
            self.assertIn("Dr A", msg)

        with patch.object(chatbot, "_build_live_db_context", return_value=("", [])), \
             patch.object(chatbot, "get_llm", return_value=RunnableLambda(lambda _: AIMessage(content="   "))):
            msg_blank, _, route_blank, _, _ = chatbot._generate_reply("hi there", [])
            self.assertEqual(route_blank, "general")
            self.assertIn("What would you like to check?", msg_blank)

        with patch.object(chatbot, "_build_live_db_context", return_value=("", [])), \
             patch.object(chatbot, "get_llm", return_value=None):
            msg_kb, _, route_kb, _, _ = chatbot._generate_reply("how to book appointment", [])
            self.assertEqual(route_kb, "pulsecare_kb")
            self.assertIn("navigation bar", msg_kb)
            msg_gen, _, route_gen, _, _ = chatbot._generate_reply("hi there", [])
            self.assertEqual(route_gen, "general")
            self.assertIn("What would you like to check?", msg_gen)

        # Direct async route checks (send_message, stream_message with citations & truncation, feedback > 500, clear_session)
        scope = {"type": "http", "headers": [(b"authorization", b"Bearer abc")]}
        fake_req = StarletteRequest(scope)
        long_hist = [{"role": "user", "content": f"u{i}"} for i in range(25)]
        chatbot._sessions["long-sid"] = list(long_hist)

        async def _run_routes():
            with patch.object(chatbot, "_fetch_backend_json", return_value=None), \
                 patch.object(chatbot, "get_llm", return_value=None):
                out = await chatbot.send_message(chatbot.ChatInput(message="book appointment", session_id="long-sid"), fake_req)
                self.assertEqual(out.info_badge, "verified")
                self.assertEqual(len(chatbot._sessions["long-sid"]), chatbot._MAX_HISTORY_PER_SESSION)

                chatbot._sessions["long-sid2"] = list(long_hist)
                with patch.object(chatbot.asyncio, "sleep", return_value=None):
                    stream_resp = await chatbot.stream_message(
                        chatbot.ChatInput(message="how to book pharmacy medicine", session_id="long-sid2"), fake_req
                    )
                    chunks = []
                    async for part in stream_resp.body_iterator:
                        chunks.append(part.decode() if isinstance(part, bytes) else part)
                    joined = "".join(chunks)
                    self.assertIn("event: citations", joined)
                    self.assertIn("event: done", joined)
                    self.assertEqual(len(chatbot._sessions["long-sid2"]), chatbot._MAX_HISTORY_PER_SESSION)

                    # Stream with no citations (general query)
                    stream_no_cite = await chatbot.stream_message(
                        chatbot.ChatInput(message="hello there", session_id="no-cite-sid"), fake_req
                    )
                    chunks_nc = []
                    async for part in stream_no_cite.body_iterator:
                        chunks_nc.append(part.decode() if isinstance(part, bytes) else part)
                    self.assertNotIn("event: citations", "".join(chunks_nc))

                chatbot._feedback_log.clear()
                fb_small = await chatbot.submit_feedback(chatbot.FeedbackInput(message_id=1, rating="thumbs_up"))
                self.assertEqual(fb_small["status"], "recorded")
                chatbot._feedback_log.extend([{"message_id": i, "rating": "thumbs_up"} for i in range(505)])
                fb = await chatbot.submit_feedback(chatbot.FeedbackInput(message_id=999, rating="thumbs_down"))
                self.assertEqual(fb["status"], "recorded")
                self.assertEqual(len(chatbot._feedback_log), 500)

                clr = await chatbot.clear_session("long-sid")
                self.assertEqual(clr["status"], "cleared")

        asyncio.run(_run_routes())


if __name__ == "__main__":
    unittest.main()

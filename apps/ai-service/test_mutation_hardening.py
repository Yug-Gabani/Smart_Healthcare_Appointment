import asyncio
import json
import os
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
from starlette.requests import Request as StarletteRequest

import chatbot
import graph
import history_summary
import llm_factory
import queue_advisor
import triage


class LlmFactoryMutationHardeningTests(unittest.TestCase):
    def test_exact_provider_models_defaults_and_whitespace_keys(self):
        with patch.dict(os.environ, {"GOOGLE_API_KEY": "   ", "OPENROUTER_API_KEY": "  \t "}, clear=False):
            self.assertEqual(llm_factory.active_provider(), "none")
            self.assertEqual(llm_factory.active_model(), "")
            self.assertIsNone(llm_factory.get_llm())

        fake_google = types.ModuleType("langchain_google_genai")
        fake_google.ChatGoogleGenerativeAI = lambda **kw: ("google", kw)
        fake_openai = types.ModuleType("langchain_openai")
        fake_openai.ChatOpenAI = lambda **kw: ("openrouter", kw)

        with patch.dict(sys.modules, {"langchain_google_genai": fake_google, "langchain_openai": fake_openai}):
            with patch.dict(
                os.environ,
                {"GOOGLE_API_KEY": "g-key", "OPENROUTER_API_KEY": "or-key", "GOOGLE_MODEL": "gemini-2.5-flash-lite"},
                clear=False,
            ):
                self.assertEqual(llm_factory.active_provider(), "google")
                self.assertEqual(llm_factory.active_model(), "gemini-2.5-flash-lite")
                tag, kw = llm_factory.get_llm()
                self.assertEqual(tag, "google")
                self.assertEqual(kw["model"], "gemini-2.5-flash-lite")
                self.assertEqual(kw["google_api_key"], "g-key")
                self.assertEqual(kw["temperature"], 0.1)
                self.assertEqual(kw["max_output_tokens"], 512)

            with patch.dict(
                os.environ,
                {"GOOGLE_API_KEY": "", "OPENROUTER_API_KEY": "or-key", "OPENROUTER_MODEL": "anthropic/claude-haiku-4.5"},
                clear=False,
            ):
                self.assertEqual(llm_factory.active_provider(), "openrouter")
                self.assertEqual(llm_factory.active_model(), "anthropic/claude-haiku-4.5")
                tag, kw = llm_factory.get_llm()
                self.assertEqual(tag, "openrouter")
                self.assertEqual(kw["model"], "anthropic/claude-haiku-4.5")
                self.assertEqual(kw["openai_api_key"], "or-key")
                self.assertEqual(kw["openai_api_base"], "https://openrouter.ai/api/v1")
                self.assertEqual(
                    kw["default_headers"],
                    {"HTTP-Referer": "https://pulsecare.local", "X-Title": "PulseCare"},
                )
                self.assertEqual(kw["temperature"], 0.1)
                self.assertEqual(kw["max_tokens"], 512)

    def test_extract_text_edge_values(self):
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=[])), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=[{"text": "", "content": "ok"}, {"text": 99}])), "ok")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=[SimpleNamespace(text=None)])), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=0)), "0")


class TriageMutationHardeningTests(unittest.TestCase):
    def test_deterministic_boundaries_specialties_and_exact_strings(self):
        with patch.object(triage, "_factory_get_llm", return_value=None) as mock_fac:
            self.assertIsNone(triage._get_llm())
            mock_fac.assert_called_once_with(temperature=0.1, max_tokens=512, title="PulseCare Pre-Visit Triage")

        # Exact boundary checks: pain 8 (EMERGENCY), pain 7 (URGENT), pain 5 (URGENT), pain 4 & duration 2 (ROUTINE), duration 3 (URGENT)
        r_p8 = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="Leg ache", symptoms=[], duration_days=1, pain_level=8)
        )
        self.assertEqual(r_p8.urgency, "EMERGENCY")
        self.assertEqual(r_p8.red_flags, ["Severe pain (8/10)"])
        self.assertEqual(r_p8.confidence, 0.70)
        self.assertFalse(r_p8.ai_powered)
        self.assertIn("Emergency department care", r_p8.rationale)
        self.assertEqual(
            r_p8.recommended_actions,
            [
                "Go to the nearest emergency department or call an ambulance now.",
                "Do not drive yourself if symptoms are severe.",
            ],
        )

        # Dedup check: chest_pain=True avoids adding duplicate 'Keyword: chest pain'
        r_dup = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="chest pain", symptoms=[], duration_days=1, pain_level=3, chest_pain=True, shortness_of_breath=True)
        )
        self.assertEqual(r_dup.red_flags, ["Chest pain reported", "Shortness of breath reported"])
        self.assertEqual(r_dup.suggested_specialty, "Cardiology")

        # Keyword-only red flag
        r_kw = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="sudden anaphylaxis", symptoms=[], duration_days=1, pain_level=2)
        )
        self.assertEqual(r_kw.red_flags, ["Keyword: anaphylaxis"])
        self.assertEqual(r_kw.suggested_specialty, "Emergency & Internal Medicine")

        # Pain 5 -> URGENT, Pain 4 & duration 2 -> ROUTINE, duration 3 -> URGENT
        r_p5 = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="Mild nausea", symptoms=[], duration_days=1, pain_level=5)
        )
        self.assertEqual(r_p5.urgency, "URGENT")
        self.assertEqual(r_p5.suggested_specialty, "Gastroenterology")
        self.assertEqual(len(r_p5.recommended_actions), 2)

        r_p4_d2 = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="Checkup", symptoms=[], duration_days=2, pain_level=4)
        )
        self.assertEqual(r_p4_d2.urgency, "ROUTINE")
        self.assertEqual(r_p4_d2.suggested_specialty, "General Medicine")

        r_d3 = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="Knee sprain", symptoms=[], duration_days=3, pain_level=2)
        )
        self.assertEqual(r_d3.urgency, "URGENT")
        self.assertEqual(r_d3.suggested_specialty, "Orthopedics")

        # Remaining specialties
        self.assertEqual(
            triage._deterministic_assessment(
                triage.TriageAssessRequest(chief_complaint="Pediatric check", duration_days=1, pain_level=1)
            ).suggested_specialty,
            "Pediatrics",
        )
        self.assertEqual(
            triage._deterministic_assessment(
                triage.TriageAssessRequest(chief_complaint="Pregnancy checkup", duration_days=1, pain_level=1)
            ).suggested_specialty,
            "Obstetrics & Gynaecology",
        )

    def test_parse_llm_output_clamping_slicing_and_prompt(self):
        req = triage.TriageAssessRequest(chief_complaint="Rash", symptoms=["itching"], duration_days=1, pain_level=2)
        fb = triage._deterministic_assessment(req)

        # Clamp <0 and >1, slice list >6, strip whitespace & skip blanks
        low = triage._parse_llm_output(
            json.dumps({
                "urgency": "routine",
                "rationale": "",
                "suggested_specialty": "",
                "red_flags": ["", "a", "b", "c", "d", "e", "f", "g"],
                "recommended_actions": [" ", "1", "2", "3", "4", "5", "6", "7"],
                "confidence": -0.5,
            }),
            fb,
        )
        self.assertEqual(low.urgency, "ROUTINE")
        self.assertEqual(low.rationale, fb.rationale)
        self.assertEqual(low.suggested_specialty, fb.suggested_specialty)
        self.assertEqual(low.red_flags, ["a", "b", "c", "d", "e", "f"])
        self.assertEqual(low.recommended_actions, ["1", "2", "3", "4", "5", "6"])
        self.assertEqual(low.confidence, 0.0)

        high = triage._parse_llm_output('{"confidence": 1.8}', fb)
        self.assertEqual(high.confidence, 1.0)

        captured_prompts = []

        def _capture_llm(prompt_val):
            captured_prompts.append(str(prompt_val))
            return AIMessage(content='{"urgency":"URGENT","rationale":"Seen","suggested_specialty":"Dermatology","red_flags":[],"recommended_actions":["Book today"],"confidence":0.9}')

        with patch.object(triage, "_get_llm", return_value=RunnableLambda(_capture_llm)):
            res = triage.assess_triage(req)
            self.assertEqual(res.urgency, "URGENT")
            self.assertEqual(res.confidence, 0.9)
            self.assertIn("Chief complaint: Rash", captured_prompts[0])
            self.assertIn("Duration (days): 1", captured_prompts[0])


class QueueAdvisorMutationHardeningTests(unittest.TestCase):
    def test_queue_exact_ordering_counts_and_alerts(self):
        with patch.object(queue_advisor, "_factory_get_llm", return_value=None) as mock_fac:
            self.assertIsNone(queue_advisor.get_llm())
            mock_fac.assert_called_once_with(temperature=0.1, max_tokens=1024, title="PulseCare Doctor Queue Advisor")

        empty = queue_advisor.analyze_doctor_queue([])
        self.assertEqual(empty.overall_assessment, "Queue is currently empty. No pending patient appointments.")
        self.assertEqual(empty.priority_recommendation, "No immediate clinical actions required.")
        self.assertEqual(empty.emergency_count, 0)
        self.assertEqual(empty.urgent_count, 0)
        self.assertEqual(empty.routine_count, 0)
        self.assertEqual(empty.clinical_alerts, [])

        # Critical keyword with RTN + confidence tie-break + None confidence defaulting to 50
        q = [
            queue_advisor.QueuePatientItem(id="a", patient_id="P1", patient_name="A", chief_complaint="Routine check", urgency="RTN", confidence=None),
            queue_advisor.QueuePatientItem(id="b", patient_id="P2", patient_name="B", chief_complaint="Mild headache", urgency="URG", confidence=80),
            queue_advisor.QueuePatientItem(id="c", patient_id="P3", patient_name="C", chief_complaint="Chest pain", urgency="RTN", confidence=40),
            queue_advisor.QueuePatientItem(id="d", patient_id="P4", patient_name="D", chief_complaint="Severe stroke", urgency="EMG", confidence=90),
        ]
        fb = queue_advisor.fallback_clinical_triage(q, "Dr. Sen")
        self.assertEqual(fb.suggested_order_ids, ["d", "c", "b", "a"])
        self.assertEqual(fb.emergency_count, 1)
        self.assertEqual(fb.urgent_count, 1)
        self.assertEqual(fb.routine_count, 2)
        self.assertEqual(len(fb.clinical_alerts), 3)
        self.assertIn("Prioritize D (P4) immediately.", fb.priority_recommendation)
        self.assertIn("Queue contains 1 emergency case(s) and 1 urgent case(s).", fb.overall_assessment)

        urg_fb = queue_advisor.fallback_clinical_triage([q[0], q[1]], "Dr. Sen")
        self.assertIn("Attend to urgent appointments first (B)", urg_fb.priority_recommendation)
        self.assertIn("1 urgent case(s) detected", urg_fb.overall_assessment)

        rtn_fb = queue_advisor.fallback_clinical_triage([q[0]], "Dr. Sen")
        self.assertEqual(rtn_fb.clinical_alerts, ["All patients presenting with stable routine symptoms."])
        self.assertIn("1 routine consultations", rtn_fb.overall_assessment)

        # LLM empty overall/priority fallback strings & captured prompt items
        prompts = []

        def _capture_q(p):
            prompts.append(str(p))
            return AIMessage(content='{"overall_assessment":"","priority_recommendation":"","suggested_order_ids":["d"],"clinical_alerts":[]}')

        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(_capture_q)):
            out = queue_advisor.analyze_doctor_queue(q, "Dr. Sen")
            self.assertEqual(out.overall_assessment, "Queue evaluated: 1 emergency, 1 urgent.")
            self.assertEqual(out.priority_recommendation, "Review patients according to urgency.")
            self.assertEqual(out.suggested_order_ids, ["d", "a", "b", "c"])
            self.assertIn("[1] ID: a | Patient: A (P1)", prompts[0])


class HistorySummaryAndChatbotHardeningTests(unittest.TestCase):
    def test_history_summary_exact_slicing_and_formatting(self):
        with patch.object(history_summary, "_factory_get_llm", return_value=None) as mock_fac:
            req = history_summary.PatientHistorySummaryRequest(
                patient_name="Meera",
                patient_age=30,
                patient_gender="FEMALE",
                allergies="  Dust  ",
                conditions="  Asthma  ",
                past_visits=[
                    history_summary.PastVisitItem(
                        date="2026-11-01",
                        doctor_name="Dr. K",
                        specialty="Pulmonology",
                        status="COMPLETED",
                        chief_complaint="Wheezing",
                        prescribed_medications=[f"Med{i}" for i in range(7)],
                    )
                ],
                questionnaires=[
                    history_summary.QuestionnaireItem(
                        chief_complaint="Breathless",
                        duration_days=4,
                        pain_level=5,
                        fever=True,
                        chest_pain=True,
                        shortness_of_breath=True,
                        urgency="URGENT",
                    )
                ],
            )
            res = history_summary.summarize_patient_history(req)
            mock_fac.assert_called_once_with(temperature=0.15, max_tokens=512, title="PulseCare Patient History Summary")
            self.assertEqual(res.disclaimer, history_summary.ADVISORY_DISCLAIMER)
            self.assertIn("Meera (30-year-old female) has 1 recorded prior visit(s) (1 completed)", res.plain_language_summary)
            self.assertIn("Known allergies: Dust.", res.plain_language_summary)
            self.assertIn("Reported chronic conditions: Asthma.", res.plain_language_summary)
            self.assertEqual(len(res.key_highlights), 5)
            # Only 5 unique meds kept
            self.assertIn("Med4", res.plain_language_summary)
            self.assertNotIn("Med5", res.plain_language_summary)

        # Test LLM highlights slicing [:5] and blank highlight stripping
        llm_msg = AIMessage(content=json.dumps({
            "plain_language_summary": " Concise summary ",
            "key_highlights": ["", "h1", "h2", "h3", "h4", "h5", "h6"],
        }))
        with patch.object(history_summary, "_factory_get_llm", return_value=RunnableLambda(lambda _: llm_msg)):
            out = history_summary.summarize_patient_history(req)
            self.assertEqual(out.plain_language_summary, "Concise summary")
            self.assertEqual(out.key_highlights, ["h1", "h2", "h3", "h4", "h5"])

    def test_chatbot_sequence_eviction_citations_and_stream_details(self):
        chatbot._sessions.clear()
        chatbot._feedback_log.clear()

        id1 = chatbot._next_message_id()
        id2 = chatbot._next_message_id()
        self.assertEqual(id2, id1 + 1)

        # LRU eviction exact order: s1 accessed -> s2 oldest -> s3 added -> s2 evicted, s1 & s3 remain
        orig_max = chatbot._MAX_SESSIONS
        try:
            chatbot._MAX_SESSIONS = 2
            chatbot._get_or_create_session("s1")
            chatbot._get_or_create_session("s2")
            chatbot._get_or_create_session("s1")
            chatbot._get_or_create_session("s3")
            self.assertNotIn("s2", chatbot._sessions)
            self.assertIn("s1", chatbot._sessions)
            self.assertIn("s3", chatbot._sessions)
        finally:
            chatbot._MAX_SESSIONS = orig_max
            chatbot._sessions.clear()

        # Citations capped at 2 & sorted descending
        cites = chatbot._retrieve_citations("book appointment slot pay razorpay pharmacy medicine order cart cancel refund")
        self.assertEqual(len(cites), 2)
        self.assertTrue(cites[0].title)
        self.assertTrue(cites[0].section)
        self.assertTrue(cites[0].snippet)

        # _extract_specialty_hint coverage for remaining stems
        for phrase, expected in [
            ("skin rash", "Dermatology"),
            ("neuro consult", "Neurology"),
            ("bone pain", "Orthopedics"),
            ("child fever", "Pediatrics"),
            ("mental health", "Psychiatry"),
            ("ear ache", "ENT"),
            ("gynec visit", "Gynecology"),
            ("eye check", "Ophthalmology"),
            ("general physician", "General Medicine"),
        ]:
            self.assertEqual(chatbot._extract_specialty_hint(phrase), expected)

        # _suggest_actions cap at 3
        self.assertEqual(
            chatbot._suggest_actions("book pharmacy prescription lab record", False),
            ["Book a Visit", "Open Pharmacy", "Open Medical Records"],
        )

        # _generate_reply passes at most 6 recent history messages and respects get_llm args
        seen_msgs = []

        def _cap_chat(msgs):
            seen_msgs.append(msgs)
            return AIMessage(content="Concise answer")

        hist8 = [{"role": "user" if i % 2 == 0 else "assistant", "content": f"m{i}"} for i in range(8)]
        with patch.object(chatbot, "_build_live_db_context", return_value=("", [])), \
             patch.object(chatbot, "get_llm", return_value=RunnableLambda(_cap_chat)) as mock_gllm:
            reply, _, route, is_emg, _ = chatbot._generate_reply("hello", hist8)
            self.assertEqual(reply, "Concise answer")
            self.assertEqual(route, "general")
            self.assertFalse(is_emg)
            mock_gllm.assert_called_once_with(temperature=0.1, max_tokens=500, title="PulseCare Chatbot")
            # 1 system + 6 history + 1 current = 8
            self.assertEqual(len(seen_msgs[0]), 8)
            self.assertEqual(seen_msgs[0][1].content, "m2")

        # Streaming token formatting check
        req = StarletteRequest({"type": "http", "headers": []})

        async def _check_stream():
            with patch.object(chatbot, "_build_live_db_context", return_value=("LIVE DOCTORS DATABASE:\nDr. A", [chatbot.Citation(title="T", section="S")])), \
                 patch.object(chatbot, "get_llm", return_value=None), \
                 patch.object(chatbot.asyncio, "sleep", return_value=None):
                out = await chatbot.send_message(chatbot.ChatInput(message="find doctor", session_id="s-check"), req)
                self.assertGreaterEqual(out.latency_ms, 0)
                self.assertNotIn("LIVE DOCTORS DATABASE:", out.content)

                resp = await chatbot.stream_message(chatbot.ChatInput(message="find doctor", session_id="s-stream"), req)
                raw_events = "".join(
                    [part.decode() if isinstance(part, bytes) else part async for part in resp.body_iterator]
                )
                self.assertIn('"info_badge": "verified"', raw_events)
                self.assertIn('"is_emergency": false', raw_events)

        asyncio.run(_check_stream())

    def test_build_consultation_summary_graph_end_to_end(self):
        compiled = graph.build_consultation_summary_graph()
        with patch.object(graph, "get_llm", return_value=None):
            res = compiled.invoke({
                "patient_name": "P",
                "doctor_name": "D",
                "chief_complaint": "Fever",
                "transcript": "[10:00] P (PATIENT): Fever 101°F for 2 days.\n[10:01] D (DOCTOR): Hydrate and rest.",
                "doctor_notes": "Drink fluids",
                "clinician_observations": "Mild fever",
                "clinician_prescribed_actions": "Paracetamol",
                "clinician_follow_up": "Follow up in 48h",
                "cleaned_transcript": "",
                "condensed_transcript": "",
                "key_points": [],
                "needs_ai_synthesis": True,
                "communication_summary": None,
                "observations": None,
                "doctor_advice": None,
                "prescribed_actions": None,
                "follow_up": None,
                "safety_disclaimer": None,
            })
            self.assertEqual(res["observations"], "Mild fever")
            self.assertEqual(res["prescribed_actions"], "Paracetamol")
            self.assertEqual(res["follow_up"], "Follow up in 48h")
            self.assertIn("P", res["communication_summary"])
            self.assertGreaterEqual(len(res["key_points"]), 1)

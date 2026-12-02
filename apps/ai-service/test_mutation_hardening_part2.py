import json
import os
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import chatbot
import graph
import history_summary
import llm_factory
import queue_advisor
import triage


class LlmFactoryRemainingMutantsTests(unittest.TestCase):
    def test_unset_env_vars_custom_models_and_missing_attrs(self):
        # Object without .content and block with non-str truthy .text
        self.assertEqual(llm_factory.extract_text(object()), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=[object()])), "")
        self.assertEqual(llm_factory.extract_text(SimpleNamespace(content=[SimpleNamespace(text=123)])), "")

        # Unset GOOGLE_API_KEY and OPENROUTER_API_KEY completely (no default fallback leaks)
        clean_env = dict(os.environ)
        for k in ("GOOGLE_API_KEY", "OPENROUTER_API_KEY", "GOOGLE_MODEL", "OPENROUTER_MODEL"):
            clean_env.pop(k, None)

        with patch.dict(os.environ, clean_env, clear=True):
            self.assertEqual(llm_factory.active_provider(), "none")
            self.assertEqual(llm_factory.active_model(), "")

        fake_google = types.ModuleType("langchain_google_genai")
        fake_google.ChatGoogleGenerativeAI = lambda **kw: ("google", kw)
        fake_openai = types.ModuleType("langchain_openai")
        fake_openai.ChatOpenAI = lambda **kw: ("openrouter", kw)

        with patch.dict(sys.modules, {"langchain_google_genai": fake_google, "langchain_openai": fake_openai}):
            env_g_default = {**clean_env, "GOOGLE_API_KEY": "gk"}
            with patch.dict(os.environ, env_g_default, clear=True):
                self.assertEqual(llm_factory.active_model(), "gemini-2.5-flash-lite")
                _, kw = llm_factory.get_llm()
                self.assertEqual(kw["model"], "gemini-2.5-flash-lite")

            env_g_custom = {**clean_env, "GOOGLE_API_KEY": "gk", "GOOGLE_MODEL": "gemini-custom"}
            with patch.dict(os.environ, env_g_custom, clear=True):
                self.assertEqual(llm_factory.active_model(), "gemini-custom")
                _, kw = llm_factory.get_llm()
                self.assertEqual(kw["model"], "gemini-custom")

            env_or_default = {**clean_env, "OPENROUTER_API_KEY": "ok"}
            with patch.dict(os.environ, env_or_default, clear=True):
                self.assertEqual(llm_factory.active_model(), "anthropic/claude-haiku-4.5")
                _, kw = llm_factory.get_llm()
                self.assertEqual(kw["model"], "anthropic/claude-haiku-4.5")

            env_or_custom = {**clean_env, "OPENROUTER_API_KEY": "ok", "OPENROUTER_MODEL": "or-custom"}
            with patch.dict(os.environ, env_or_custom, clear=True):
                self.assertEqual(llm_factory.active_model(), "or-custom")
                _, kw = llm_factory.get_llm()
                self.assertEqual(kw["model"], "or-custom")


class TriageQueueAndHistoryRemainingMutantsTests(unittest.TestCase):
    def test_triage_exact_strings_join_dedup_and_parse_defaults(self):
        # Cross-boundary keyword formed by joining chief_complaint + symptoms with space
        r_join = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="severe", symptoms=["bleeding"], duration_days=1, pain_level=2)
        )
        self.assertEqual(r_join.red_flags, ["Keyword: severe bleeding"])
        self.assertEqual(
            r_join.rationale,
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment.",
        )

        # Dedup across two red flags joined with " "
        r_dedup2 = triage._deterministic_assessment(
            triage.TriageAssessRequest(
                chief_complaint="chest pain",
                symptoms=["shortness of breath"],
                duration_days=1,
                pain_level=2,
                chest_pain=True,
                shortness_of_breath=True,
            )
        )
        self.assertEqual(r_dedup2.red_flags, ["Chest pain reported", "Shortness of breath reported"])

        r_urg = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="feverish", symptoms=[], duration_days=1, pain_level=2, fever=True)
        )
        self.assertEqual(
            r_urg.rationale,
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended.",
        )
        self.assertEqual(
            r_urg.recommended_actions,
            [
                "Book a same-day appointment with a doctor.",
                "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
            ],
        )

        r_rtn = triage._deterministic_assessment(
            triage.TriageAssessRequest(chief_complaint="mild check", symptoms=[], duration_days=2, pain_level=4)
        )
        self.assertEqual(
            r_rtn.rationale,
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate.",
        )
        self.assertEqual(
            r_rtn.recommended_actions,
            [
                "Book a routine appointment at your convenience within the next few days.",
                "Rest, hydrate, and monitor symptoms.",
            ],
        )

        # Parse defaults on empty dict vs valid explicit urgencies
        fb = r_rtn
        parsed_empty = triage._parse_llm_output("{}", fb)
        self.assertEqual(parsed_empty.urgency, "ROUTINE")
        self.assertEqual(parsed_empty.confidence, fb.confidence)
        self.assertEqual(parsed_empty.rationale, fb.rationale)
        self.assertEqual(parsed_empty.suggested_specialty, fb.suggested_specialty)
        self.assertEqual(parsed_empty.red_flags, fb.red_flags)
        self.assertEqual(parsed_empty.recommended_actions, fb.recommended_actions)
        self.assertTrue(parsed_empty.ai_powered)
        self.assertEqual(triage._parse_llm_output('{"urgency":"emergency"}', fb).urgency, "EMERGENCY")
        self.assertEqual(triage._parse_llm_output('{"urgency":"urgent"}', fb).urgency, "URGENT")

    def test_queue_advisor_full_word_urgencies_and_exact_alerts(self):
        q = [
            queue_advisor.QueuePatientItem(id="1", patient_id="P1", patient_name="U1", chief_complaint=None, urgency="unknown_tier", confidence=10),
            queue_advisor.QueuePatientItem(id="2", patient_id="P2", patient_name="R1", chief_complaint="Mild", urgency="routine", confidence=60),
            queue_advisor.QueuePatientItem(id="3", patient_id="P3", patient_name="U2", chief_complaint="Fever", urgency="urgent", confidence=50),
            queue_advisor.QueuePatientItem(id="4", patient_id="P4", patient_name="E1", chief_complaint="Acute", urgency="emergency", confidence=40),
        ]
        res = queue_advisor.fallback_clinical_triage(q, "Dr. Rao")
        self.assertEqual(res.suggested_order_ids, ["4", "3", "2", "1"])
        self.assertEqual(res.emergency_count, 1)
        self.assertEqual(res.urgent_count, 1)
        self.assertEqual(res.routine_count, 1)
        self.assertEqual(
            res.clinical_alerts,
            [
                "🚨 Immediate Alert for E1 (P4): Acute - potential acute risk.",
                "⚠️ Urgent Review for U2 (P3): Fever.",
            ],
        )
        # Verify None chief_complaint handling when marked EMG
        q_none = [queue_advisor.QueuePatientItem(id="9", patient_id="P9", patient_name="N9", chief_complaint=None, urgency="EMG")]
        res_none = queue_advisor.fallback_clinical_triage(q_none, "Dr. Rao")
        self.assertIn("No complaint reported", res_none.clinical_alerts[0])

    def test_history_summary_exact_fallbacks_limits_and_logging(self):
        # Lowercase prefer_not_to_say omitted, None age/gender -> Patient, empty latest visit fields -> fallbacks, 4th visit meds skipped
        req = history_summary.PatientHistorySummaryRequest(
            patient_name="Kiran",
            patient_age=None,
            patient_gender="prefer_not_to_say",
            past_visits=[
                history_summary.PastVisitItem(date="", doctor_name="", specialty="", status="BOOKED", chief_complaint="", prescribed_medications=["M1"]),
                history_summary.PastVisitItem(date="d2", status="COMPLETED", prescribed_medications=["M2"]),
                history_summary.PastVisitItem(date="d3", status="COMPLETED", prescribed_medications=["M3"]),
                history_summary.PastVisitItem(date="d4", status="COMPLETED", prescribed_medications=["Excluded4thMed"]),
            ],
            questionnaires=[
                history_summary.QuestionnaireItem(chief_complaint="", duration_days=2, pain_level=3, fever=True, chest_pain=True, shortness_of_breath=True, urgency="URGENT")
            ],
        )
        fb = history_summary.fallback_summary(req)
        self.assertIn(
            "Kiran (Patient) has 4 recorded prior visit(s) (3 completed), most recently on an earlier date with a clinician (General) for follow-up care.",
            fb.plain_language_summary,
        )
        self.assertIn("Previously prescribed medications include M1, M2, M3.", fb.plain_language_summary)
        self.assertNotIn("Excluded4thMed", fb.plain_language_summary)
        self.assertIn("Flagged symptoms: fever, chest pain, shortness of breath.", fb.plain_language_summary)
        self.assertIn("Recent medications: M1, M2, M3", fb.key_highlights)
        self.assertIn("Latest questionnaire: N/A — 2d, pain 3/10 (URGENT)", fb.key_highlights)
        self.assertIn("Reported warning symptoms: fever, chest pain, shortness of breath", fb.key_highlights)

        # Gender underscore replacement + no visits highlight exact text
        nb = history_summary.fallback_summary(
            history_summary.PatientHistorySummaryRequest(patient_name="Sam", patient_gender="NON_BINARY")
        )
        self.assertIn("Sam (non binary) has no prior visits recorded on PulseCare.", nb.plain_language_summary)
        self.assertEqual(nb.key_highlights, ["First recorded visit on platform (no prior visit history)."])

        # Prompt defaults & warning log on exception
        seen = []

        def _fail(_p):
            seen.append(str(_p))
            raise RuntimeError("hist err")

        with patch.object(history_summary, "_factory_get_llm", return_value=RunnableLambda(_fail)), \
             self.assertLogs("pulsecare.history_summary", level="WARNING") as cm:
            history_summary.summarize_patient_history(history_summary.PatientHistorySummaryRequest(patient_name="Sam"))
            self.assertIn("Age: Unknown", seen[0])
            self.assertIn("None reported", seen[0])
            self.assertIn("Not specified", seen[0])
            self.assertTrue(any("hist err" in line for line in cm.output))


class ChatbotRemainingMutantsTests(unittest.TestCase):
    def test_fetch_url_headers_single_overlap_citations_and_all_context_triggers(self):
        captured = []

        class _Client:
            def __init__(self, timeout=None):
                self.timeout = timeout

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def get(self, url, headers=None):
                captured.append((url, headers, self.timeout))
                return SimpleNamespace(status_code=200, json=lambda: [{"ok": 1}])

        with patch.object(chatbot.httpx, "Client", _Client):
            chatbot._fetch_backend_json("/api/v1/ping")
            self.assertEqual(captured[0], (f"{chatbot.BACKEND_URL}/api/v1/ping", {}, 4.0))

        # Single-keyword overlap > 0 (kills overlap > 1)
        single = chatbot._retrieve_citations("razorpay")
        self.assertEqual(len(single), 1)
        self.assertEqual(single[0].title, "PulseCare Appointment Booking & Payment")

        # Test each trigger keyword group & specialty stem + >8 capping + empty appointments message
        docs_10 = [
            {
                "fullName": f"Dr {i}",
                "specialty": "Cardiology" if i < 2 else "Dermatology",
                "hospital": None if i == 0 else "CityCare",
                "consultationFee": 500 if i == 0 else None,
                "rating": None if i == 0 else 4.5,
                "openSlotCount": i,
            }
            for i in range(10)
        ]
        hosps_10 = [{"name": f"H{i}", "city": "Surat", "state": "GJ"} for i in range(10)]
        meds_10 = [{"name": f"Drug{i}", "price": 10 + i, "stockQuantity": i} for i in range(10)]

        def _fake_fetch(path, auth_header=None):
            if path == "/api/v1/doctors":
                return docs_10
            if path.startswith("/api/v1/hospitals"):
                return hosps_10
            if path.startswith("/api/v1/pharmacy"):
                return meds_10
            if path == "/api/v1/appointments":
                return []
            return None

        with patch.object(chatbot, "_fetch_backend_json", side_effect=_fake_fetch):
            for doc_kw in ("doctor", "doctors", "specialist", "available", "fee", "slot", "how many", "registered", "find"):
                c, cites = chatbot._build_live_db_context(doc_kw, None)
                self.assertIn("Total approved doctors in PulseCare database: 10.", c)
                self.assertIn("Dr 7", c)
                self.assertNotIn("Dr 8", c)
                self.assertEqual(cites[0].section, "All Specialties")

            for spec_kw in ("cardiolog", "dermatolog", "neurolog", "orthoped", "pediatric", "psychiatr", "ent", "gynec", "ophthalm", "general medicine"):
                c, _ = chatbot._build_live_db_context(spec_kw, None)
                self.assertIn("Breakdown by specialty:", c)

            for hosp_kw in ("hospital", "hospitals", "clinic", "clinics", "city", "location"):
                c, cites = chatbot._build_live_db_context(hosp_kw, None)
                self.assertIn("Showing 8 registered partner hospital(s).", cites[0].snippet)
                self.assertNotIn("H8", c)

            for med_kw in ("medicine", "medicines", "pharmacy", "tablet", "drug", "price", "stock"):
                c, cites = chatbot._build_live_db_context(med_kw, None)
                self.assertIn("Showing 8 medicine(s) from the live pharmacy catalog.", cites[0].snippet)
                self.assertNotIn("Drug8", c)

            for appt_kw in ("my appointment", "my appointments", "upcoming", "my booking", "my visit"):
                c, cites = chatbot._build_live_db_context(appt_kw, "Bearer tok")
                self.assertIn("YOUR LIVE APPOINTMENTS (0 total):\nNo appointments booked yet.", c)
                self.assertEqual(cites[-1].snippet, "You currently have 0 appointment(s) on record.")

        # _suggest_actions individual triggers
        for kw in ("book", "doctor", "appointment", "symptom", "pain", "fever", "cardio"):
            self.assertIn("Book a Visit", chatbot._suggest_actions(kw, False))
        for kw in ("prescription", "medicine", "pharmacy"):
            self.assertIn("Open Pharmacy", chatbot._suggest_actions(kw, False))
        for kw in ("record", "report", "lab"):
            self.assertIn("Open Medical Records", chatbot._suggest_actions(kw, False))


class GraphRemainingMutantsTests(unittest.TestCase):
    def test_boundaries_formatting_prompt_and_builder(self):
        with patch.object(graph, "_factory_get_llm", return_value=None) as mock_fac:
            self.assertIsNone(graph.get_llm())
            mock_fac.assert_called_once_with(temperature=0.15, max_tokens=900, title="PulseCare Consultation Summary")

        # route_transcript_compression exact boundary (> 2800 vs >= 2800)
        with patch.object(graph, "get_llm", return_value="dummy"):
            self.assertEqual(
                graph.route_transcript_compression({"cleaned_transcript": "a" * graph.LONG_TRANSCRIPT_CHAR_THRESHOLD}),
                "condense",
            )
            self.assertEqual(
                graph.route_transcript_compression({"cleaned_transcript": "a" * (graph.LONG_TRANSCRIPT_CHAR_THRESHOLD + 1)}),
                "map_reduce_condense",
            )

        # CRLF turn parsing and partial _format_turn
        turns = graph._parse_transcript_turns("Pat (PATIENT): Hello\r\n[09:05] Note")
        self.assertEqual(len(turns), 2)
        self.assertEqual(graph._format_turn({"time": "09:05", "speaker": "Pat", "role": "", "text": "Hi"}), "[09:05] Hi")
        self.assertEqual(graph._format_turn({"time": "", "speaker": "Pat", "role": "", "text": "Hi"}), "Hi")

        # _extractive_condense max_points=8 cap + clinical/digit/doctor scoring
        ten_turns = "\n".join(f"Doc (DOCTOR): Take fever dose {i}mg daily?" for i in range(10))
        _, pts8 = graph._extractive_condense(ten_turns)
        self.assertEqual(len(pts8), 8)

        # _parse_bullets max_points=8 cap & CRLF
        ten_bullets = "\r\n".join(f"- Point {i}" for i in range(10))
        self.assertEqual(len(graph._parse_bullets(ten_bullets)), 8)

        # SHORT_TRANSCRIPT_CHAR_THRESHOLD exact boundary (<= 450 vs > 450)
        short_exact = "Pat (PATIENT): " + ("x" * (graph.SHORT_TRANSCRIPT_CHAR_THRESHOLD - len("Pat (PATIENT): ")))
        assert len(short_exact) == graph.SHORT_TRANSCRIPT_CHAR_THRESHOLD
        self.assertEqual(len(graph.condense_transcript({"cleaned_transcript": short_exact})["key_points"]), 1)

        # Multiline JSON parsing (requires re.DOTALL) + label-only without COMMUNICATION_SUMMARY
        st: graph.ConsultationState = {
            "patient_name": "P", "doctor_name": "D", "chief_complaint": "Fever",
            "transcript": "", "doctor_notes": "", "clinician_observations": "",
            "clinician_prescribed_actions": "", "clinician_follow_up": "",
            "cleaned_transcript": "", "condensed_transcript": "", "key_points": ["K1", "K2", "K3", "K4", "K5", "K6", "K7"],
            "needs_ai_synthesis": True, "communication_summary": None, "observations": None,
            "doctor_advice": None, "prescribed_actions": None, "follow_up": None, "safety_disclaimer": None,
        }
        ml_json = '{\n  "communication_summary": "Line ok.",\n  "key_points": ["A","B","C","D","E","F","G"]\n}'
        parsed_ml = graph._parse_summary_response(ml_json, st)
        self.assertEqual(len(parsed_ml["key_points"]), 6)

        lbl_no_comm = graph._parse_summary_response("OBSERVATIONS: Clear lungs", st)
        self.assertIn("Video telehealth consultation conducted between P and D", lbl_no_comm["communication_summary"])

        # _deterministic_communication_summary with all fields + 5 points sliced [:4]
        full_comm = graph._deterministic_communication_summary({
            **st,
            "clinician_observations": "Obs",
            "doctor_notes": "Notes",
            "clinician_prescribed_actions": "Rx",
            "clinician_follow_up": "3 days",
        })
        self.assertIn("Recorded observations: Obs", full_comm)
        self.assertIn("Clinician advice: Notes", full_comm)
        self.assertIn("Prescribed actions: Rx", full_comm)
        self.assertIn("Follow-up plan: 3 days", full_comm)
        self.assertIn("K4", full_comm)
        self.assertNotIn("K5", full_comm)

        # Guardrails disclaimers and key_points[:5]
        gd = graph.verify_and_enforce_guardrails({**st, "communication_summary": "Done.", "cleaned_transcript": "cough", "clinician_follow_up": "Call back"})
        self.assertEqual(len(gd["key_points"]), 5)
        self.assertEqual(gd["safety_disclaimer"], "Clinician-recorded follow-up instructions preserved cleanly.")

        compiled = graph.build_consultation_summary_graph()
        self.assertIn("clean_and_normalize_transcript", compiled.nodes)
        self.assertIn("verify_and_enforce_guardrails", compiled.nodes)

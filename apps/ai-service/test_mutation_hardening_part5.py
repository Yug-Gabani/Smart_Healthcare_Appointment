"""Part 5 mutation-hardening tests targeting remaining prompt, formatting, log, and edge-case survivors."""

import json
import os
import sys
import unittest
import uuid
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import chatbot
import graph
import history_summary
import queue_advisor
import triage


def _ai_msg(text):
    return AIMessage(content=text)


def _make_llm(fn):
    return RunnableLambda(lambda pv: fn(pv.to_messages() if hasattr(pv, "to_messages") else pv))


class ChatbotPart5Tests(unittest.TestCase):
    def setUp(self):
        chatbot._sessions.clear()

    def tearDown(self):
        chatbot._sessions.clear()

    def test_get_or_create_session_generates_valid_uuid_when_empty_or_none(self):
        sid1, turns1 = chatbot._get_or_create_session(None)
        uuid.UUID(sid1)
        self.assertNotEqual(sid1, "XXXX")
        self.assertNotEqual(sid1, "None")
        self.assertEqual(turns1, [])

        sid2, _ = chatbot._get_or_create_session("   ")
        uuid.UUID(sid2)
        self.assertNotEqual(sid1, sid2)

    def test_retrieve_citations_handles_ties_and_sorts_descending(self):
        # Tied score=1 between Cancellation and Pharmacy must not crash tuple comparison
        tied = chatbot._retrieve_citations("refund pharmacy")
        self.assertEqual(len(tied), 2)
        ranked = chatbot._retrieve_citations("cancel refund policy pharmacy")
        self.assertEqual(len(ranked), 2)
        self.assertEqual(ranked[0].title, "PulseCare Cancellation & Refund Policy")

    def test_fetch_backend_json_sends_exact_auth_header_and_handles_list_containing_data(self):
        captured = {}

        class FakeResp:
            status_code = 200

            def json(self):
                return ["data", "second"]

        class FakeClient:
            def __init__(self, timeout=0):
                captured["timeout"] = timeout

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def get(self, url, headers=None):
                captured["url"] = url
                captured["headers"] = dict(headers or {})
                return FakeResp()

        with patch("chatbot.httpx.Client", side_effect=FakeClient):
            res = chatbot._fetch_backend_json("/api/v1/doctors", auth_header="Bearer tok123")

        self.assertEqual(captured["headers"], {"Authorization": "Bearer tok123"})
        self.assertEqual(res, ["data", "second"])

    def test_build_live_db_context_exact_formats_and_all_triggers(self):
        # 1. Exact doctors unavailable string
        with patch("chatbot._fetch_backend_json", return_value=None):
            ctx, cits = chatbot._build_live_db_context("which doctor is free", None)
        self.assertEqual(
            ctx,
            "LIVE DOCTORS DATABASE: Temporarily unavailable. Do NOT guess or invent doctor counts or names; "
            "tell the user to check the Find Doctors page directly.",
        )
        self.assertEqual(cits, [])

        # 2. Exact doctors, hospitals, pharmacy, appointments formatting & joining
        def fake_fetch(path, auth_header=None):
            if "doctors" in path:
                return [
                    {"fullName": "Dr. A", "specialty": "Cardiology", "hospitalName": "City", "experienceYears": 10},
                    {"fullName": "Dr. B", "specialty": "Dermatology", "hospitalName": "Care", "experienceYears": 5},
                ]
            if "hospitals" in path:
                return {
                    "content": [
                        {"name": "Alpha Hosp"},
                        {"name": "Beta Hosp", "city": "Surat", "state": "GJ"},
                    ]
                }
            if "pharmacy" in path or "medicine" in path:
                return {
                    "content": [
                        {"name": "Aspirin"},
                        {"name": "Paracetamol", "price": 25, "stockQuantity": 40},
                    ]
                }
            if "appointments" in path:
                return [
                    {},
                    {"doctorName": "Dr. A", "doctorSpecialty": "Cardiology", "status": "BOOKED", "slotAt": "10:00"},
                ]
            return []

        msg = "show my booking hospitals clinics medicines price"
        with patch("chatbot._fetch_backend_json", side_effect=fake_fetch):
            ctx, cits = chatbot._build_live_db_context(msg, auth_header="Bearer abc")

        expected_sections = (
            "LIVE HOSPITALS DATABASE:\n"
            "- Alpha Hosp (, )\n"
            "- Beta Hosp (Surat, GJ)"
            "\n\n"
            "LIVE PHARMACY CATALOG:\n"
            "- Aspirin | Price: ₹N/A | Stock: N/A\n"
            "- Paracetamol | Price: ₹25 | Stock: 40"
            "\n\n"
            "YOUR LIVE APPOINTMENTS (2 total):\n"
            "- Doctor () | Status: None | Slot: None\n"
            "- Dr. A (Cardiology) | Status: BOOKED | Slot: 10:00"
        )
        self.assertEqual(ctx, expected_sections)
        self.assertEqual([(c.title, c.section) for c in cits], [
            ("PulseCare Partner Hospitals", "Hospital Directory"),
            ("PulseCare Pharmacy Catalog", "Live Inventory"),
            ("Your Appointments", "Live Account Data"),
        ])

        # Doctors exact title/section & multiline join
        with patch("chatbot._fetch_backend_json", side_effect=fake_fetch):
            d_ctx, d_cits = chatbot._build_live_db_context("find a specialist", None)
        self.assertEqual(
            d_ctx,
            "LIVE DOCTORS DATABASE:\n"
            "Total approved doctors in PulseCare database: 2.\n"
            "Breakdown by specialty: Cardiology: 1, Dermatology: 1.\n"
            "- Dr. A | Specialty: Cardiology | Hospital: N/A | Fee: N/A | Rating: N/A | Open slots: 0\n"
            "- Dr. B | Specialty: Dermatology | Hospital: N/A | Fee: N/A | Rating: N/A | Open slots: 0",
        )
        self.assertEqual(d_cits[0].title, "PulseCare Live Doctor Directory")
        self.assertEqual(d_cits[0].section, "All Specialties")

        # Malformed payloads & unauthenticated my visit
        with patch("chatbot._fetch_backend_json", return_value="not-a-dict-or-list"):
            bad_ctx, _ = chatbot._build_live_db_context("clinics drug my visit", None)
        self.assertEqual(bad_ctx, "")

        with patch("chatbot._fetch_backend_json", return_value={}):
            empty_ctx, _ = chatbot._build_live_db_context("hospitals medicines my booking", auth_header="Bearer x")
        self.assertEqual(empty_ctx, "")

        with patch("chatbot._fetch_backend_json", return_value=[]):
            list_appts_ctx, _ = chatbot._build_live_db_context("my booking", auth_header="Bearer x")
        self.assertEqual(list_appts_ctx, "YOUR LIVE APPOINTMENTS (0 total):\nNo appointments booked yet.")

        # Query without triggers must NOT fetch
        with patch("chatbot._fetch_backend_json", return_value=[]) as mocked_fetch:
            chatbot._build_live_db_context("hello there", auth_header="Bearer x")
        mocked_fetch.assert_not_called()

    def test_suggest_actions_all_triggers(self):
        for kw in ("doctor", "appointment", "symptom", "pain", "fever", "cardio"):
            acts = chatbot._suggest_actions(kw, is_emergency=False)
            self.assertIn("Book a Visit", acts, kw)

    def test_generate_reply_emergency_history_citations_slice_and_offline_paths(self):
        # Emergency short-circuit
        em_content, em_cits, em_route, is_em, em_acts = chatbot._generate_reply(
            "I have severe chest pain", history=[], auth_header=None
        )
        self.assertTrue(is_em)
        self.assertEqual(em_route, "emergency")
        self.assertEqual(em_cits, [])
        self.assertTrue(
            em_content.startswith("Your message mentions symptoms that may require immediate emergency care. ")
        )
        self.assertEqual(em_acts, ["Call emergency services (112 / 911)", "Go to nearest ER"])

        captured = {}

        def fake_fetch(path, auth_header=None):
            if "doctors" in path:
                return [{"fullName": "Dr. K", "specialty": "General", "hospitalName": "H1", "experienceYears": 3}]
            if "hospitals" in path:
                return [{"name": "H1", "city": "C1", "state": "S1"}]
            if "pharmacy" in path or "medicine" in path:
                return [{"name": "Med1", "price": 10, "stockQuantity": 5}]
            if "appointments" in path:
                return [{"doctorName": "Dr. K", "doctorSpecialty": "General", "status": "BOOKED", "slotAt": "09:00"}]
            return []

        def capture_llm(msgs):
            captured["messages"] = msgs
            return _ai_msg("Mocked AI reply")

        history = [
            {"role": "user", "content": "prev q"},
            {"role": "assistant", "content": "prev a"},
        ]
        # 4 live + 2 KB = 6 citations -> must slice to [:3]; captures SystemMessage, history, HumanMessage
        with patch("chatbot.get_llm", return_value=_make_llm(capture_llm)), \
             patch("chatbot._fetch_backend_json", side_effect=fake_fetch):
            reply, cits, route, emer, _ = chatbot._generate_reply(
                "book doctor appointment hospital medicine my appointments",
                history=history,
                auth_header="Bearer hdr1",
            )

        self.assertFalse(emer)
        self.assertEqual(route, "live_db")
        self.assertEqual(reply, "Mocked AI reply")
        self.assertEqual(len(cits), 3)
        sys_msg = captured["messages"][0].content
        self.assertTrue(
            sys_msg.startswith("You are PulseCare Assistant, an accurate healthcare appointment assistant for PulseCare.\n")
        )
        self.assertIn("VERIFIED PULSECARE WORKFLOWS:\n- ", sys_msg)
        self.assertNotIn("XX\nXX", sys_msg)
        self.assertEqual(captured["messages"][1].content, "prev q")
        self.assertEqual(captured["messages"][2].content, "prev a")
        self.assertEqual(
            captured["messages"][-1].content,
            "book doctor appointment hospital medicine my appointments",
        )

        # Offline fallback stripping LIVE HOSPITALS & PHARMACY headers
        with patch("chatbot.get_llm", return_value=None), \
             patch("chatbot._fetch_backend_json", side_effect=fake_fetch):
            off_live, _, _, _, _ = chatbot._generate_reply("hospitals medicines", history=[])
        self.assertNotIn("LIVE HOSPITALS DATABASE:", off_live)
        self.assertNotIn("LIVE PHARMACY CATALOG:", off_live)
        self.assertNotIn("XXXX", off_live)

        # Offline fallback with 2 KB citations joined by single space
        with patch("chatbot.get_llm", return_value=None):
            off_kb, kb_cits, kb_route, _, _ = chatbot._generate_reply("cancel refund video pdf", history=[])
        self.assertEqual(kb_route, "pulsecare_kb")
        self.assertEqual(len(kb_cits), 2)
        self.assertNotIn("XX XX", off_kb)

        # Offline fallback with neither live context nor KB hits
        with patch("chatbot.get_llm", return_value=None):
            off_generic, empty_cits, gen_route, _, _ = chatbot._generate_reply("zzzxxyyqq", history=[])
        self.assertEqual(gen_route, "general")
        self.assertEqual(empty_cits, [])
        self.assertTrue(
            off_generic.startswith(
                "I can help you check registered doctors, open slots, appointments, prescriptions, "
            )
        )


class HistorySummaryPart5Tests(unittest.TestCase):
    def test_fallback_summary_empty_flags_and_highlights_slice(self):
        payload = history_summary.PatientHistorySummaryRequest(
            patient_name="Pat",
            allergies="Pollen",
            conditions="Asthma",
            past_visits=[
                history_summary.PastVisitItem(
                    date=f"2026-01-0{i}",
                    doctor_name="Dr. D",
                    chief_complaint=f"Comp {i}",
                    prescribed_medications=["DrugX"],
                )
                for i in range(1, 3)
            ],
            questionnaires=[
                history_summary.QuestionnaireItem(
                    date="2026-01-10",
                    chief_complaint="",
                    symptoms=[],
                    duration_days=2,
                    pain_level=3,
                    fever=False,
                    chest_pain=False,
                    shortness_of_breath=False,
                ),
            ],
        )
        res = history_summary.fallback_summary(payload)
        self.assertFalse(res.ai_powered)
        self.assertEqual(res.disclaimer, history_summary.ADVISORY_DISCLAIMER)
        self.assertIn("'symptoms' lasting 2 day(s) with pain 3/10", res.plain_language_summary)
        self.assertNotIn("XXXX", res.plain_language_summary)
        self.assertNotIn("XX XX", res.plain_language_summary)
        self.assertEqual(len(res.key_highlights), 4)

    def test_summarize_patient_history_prompts_defaults_multiline_json_and_warnings(self):
        captured = []

        def fake_invoke(output):
            def _fn(msgs):
                captured.append(msgs)
                return _ai_msg(output)
            return _make_llm(_fn)

        payload_defaults = history_summary.PatientHistorySummaryRequest(
            patient_name="Asha",
            patient_age=None,
            patient_gender="",
            blood_group="",
            allergies="",
            conditions="",
            current_complaint="",
            past_visits=[
                history_summary.PastVisitItem(
                    date="2026-01-01",
                    doctor_name="Dr. V1",
                    specialty="Cardio",
                    chief_complaint="",
                    summary_advice="",
                    notes="",
                    prescribed_medications=[],
                ),
                history_summary.PastVisitItem(
                    date="2026-01-02",
                    doctor_name="Dr. V2",
                    specialty="ENT",
                    chief_complaint="Sore throat",
                    summary_advice="",
                    notes="Warm saline gargle",
                    prescribed_medications=["DrugA", "DrugB"],
                ),
            ],
            questionnaires=[
                history_summary.QuestionnaireItem(
                    date="2026-01-03",
                    chief_complaint="Fever",
                    symptoms=[],
                    duration_days=2,
                    pain_level=4,
                ),
                history_summary.QuestionnaireItem(
                    date="2026-01-04",
                    chief_complaint="Cough",
                    symptoms=["Dry cough", "Fatigue"],
                    duration_days=5,
                    pain_level=6,
                ),
            ],
        )
        multiline_json = '{\n  "plain_language_summary": "Multiline JSON works",\n  "key_highlights": ["H1"],\n  "recommended_focus": "Focus",\n  "red_flag_reminders": ["RF1"]\n}'
        with patch("history_summary._factory_get_llm", return_value=fake_invoke(multiline_json)):
            res = history_summary.summarize_patient_history(payload_defaults)

        self.assertTrue(res.ai_powered)
        self.assertEqual(res.disclaimer, history_summary.ADVISORY_DISCLAIMER)
        self.assertEqual(res.plain_language_summary, "Multiline JSON works")

        user_msg = captured[-1][1].content
        expected_visits = (
            "- [2026-01-01] Dr. V1 (Cardio) |  | Status:  | Complaint: N/A | Advice: N/A | Meds: None\n"
            "- [2026-01-02] Dr. V2 (ENT) |  | Status:  | Complaint: Sore throat | Advice: Warm saline gargle | Meds: DrugA, DrugB"
        )
        expected_quests = (
            "- [2026-01-03] Complaint: Fever | Symptoms: None | Duration: 2d | Pain: 4/10 | Fever=False, ChestPain=False, SOB=False | Urgency=ROUTINE\n"
            "- [2026-01-04] Complaint: Cough | Symptoms: Dry cough, Fatigue | Duration: 5d | Pain: 6/10 | Fever=False, ChestPain=False, SOB=False | Urgency=ROUTINE"
        )
        self.assertEqual(
            user_msg,
            "Patient: Asha (Age: Unknown, Gender: Unknown, Blood Group: Unknown)\n"
            "Allergies: None reported\n"
            "Chronic Conditions: None reported\n"
            "Upcoming Visit Complaint: Not specified\n\n"
            f"Past Visits:\n{expected_visits}\n\n"
            f"Pre-Visit Questionnaires:\n{expected_quests}",
        )

        empty_req = history_summary.PatientHistorySummaryRequest(patient_name="Empty", patient_age=22)
        with patch("history_summary._factory_get_llm", return_value=fake_invoke(multiline_json)):
            history_summary.summarize_patient_history(empty_req)
        empty_user_msg = captured[-1][1].content
        self.assertIn("Age: 22,", empty_user_msg)
        self.assertIn("Past Visits:\nNone\n\nPre-Visit Questionnaires:\nNone", empty_user_msg)

        with patch("history_summary._factory_get_llm", return_value=fake_invoke("plain text without braces")), \
             self.assertLogs("pulsecare.history_summary", level="WARNING") as cm1:
            fb1 = history_summary.summarize_patient_history(empty_req)
        self.assertFalse(fb1.ai_powered)
        self.assertIn(
            "Patient history LLM summary failed (LLM response did not contain JSON); using deterministic fallback",
            cm1.output[0],
        )

        with patch("history_summary._factory_get_llm", return_value=fake_invoke('{"plain_language_summary": ""}')), \
             self.assertLogs("pulsecare.history_summary", level="WARNING") as cm2:
            fb2 = history_summary.summarize_patient_history(empty_req)
        self.assertFalse(fb2.ai_powered)
        self.assertIn(
            "Patient history LLM summary failed (Empty plain_language_summary); using deterministic fallback",
            cm2.output[0],
        )


class QueueAdvisorPart5Tests(unittest.TestCase):
    def test_fallback_clinical_triage_urgency_ranks_confidence_and_routine_message(self):
        q = [
            queue_advisor.QueuePatientItem(id="rtn_none", patient_name="P1", patient_id="1", urgency="RTN", chief_complaint="checkup", slot="09:00", mode="ONLINE", confidence=None),
            queue_advisor.QueuePatientItem(id="rtn_505", patient_name="P2", patient_id="2", urgency="ROUTINE", chief_complaint="checkup", slot="09:15", mode="ONLINE", confidence=50.5),
            queue_advisor.QueuePatientItem(id="urg", patient_name="P3", patient_id="3", urgency="URG", chief_complaint="", slot="09:30", mode="ONLINE", confidence=80),
            queue_advisor.QueuePatientItem(id="emg", patient_name="P4", patient_id="4", urgency="EMG", chief_complaint="", slot="09:45", mode="ONLINE", confidence=80),
        ]
        res = queue_advisor.fallback_clinical_triage(q, "Doctor")
        self.assertEqual(res.suggested_order_ids, ["emg", "urg", "rtn_505", "rtn_none"])
        self.assertIn("No complaint reported", "\n".join(res.clinical_alerts))

        rtn_only = [
            queue_advisor.QueuePatientItem(id="r1", patient_name="P1", patient_id="1", urgency="ROUTINE", chief_complaint="refill", slot="10:00", mode="CLINIC"),
        ]
        rtn_res = queue_advisor.fallback_clinical_triage(rtn_only, "Doctor")
        self.assertEqual(
            rtn_res.priority_recommendation,
            "All active appointments are routine. Follow the scheduled slot timetable normally.",
        )

    def test_analyze_doctor_queue_prompts_fences_and_defaults(self):
        q = [
            queue_advisor.QueuePatientItem(id="a1", patient_name="N1", patient_id="P1", urgency="rtn", chief_complaint="Follow-up", slot="10:00", mode="VIDEO"),
            queue_advisor.QueuePatientItem(id="a2", patient_name="N2", patient_id="P2", urgency="EMG", chief_complaint="Acute", slot="10:15", mode="CLINIC"),
        ]
        captured = []

        def make_resp(text):
            def _fn(msgs):
                captured.append(msgs)
                return _ai_msg(text)
            return _make_llm(_fn)

        with patch("queue_advisor.get_llm", return_value=None):
            queue_advisor.analyze_doctor_queue(q)

        fenced_json = 'prefix\n```json\n{"overall_assessment": "", "priority_recommendation": "", "clinical_alerts": null}\n```\nsuffix'
        with patch("queue_advisor.get_llm", return_value=make_resp(fenced_json)):
            res1 = queue_advisor.analyze_doctor_queue(q)

        sys_text = captured[-1][0].content
        usr_text = captured[-1][1].content
        self.assertIn("Hospital Emergency Medical Director & AI Clinical Triage Specialist.", sys_text)
        self.assertTrue(usr_text.startswith("Attending Clinician: Doctor\n\nCurrent Total Queue:\n[1] ID: a1 "))
        self.assertIn("\n[2] ID: a2 ", usr_text)
        self.assertEqual(res1.overall_assessment, "Queue evaluated: 1 emergency, 0 urgent.")
        self.assertEqual(res1.priority_recommendation, "Review patients according to urgency.")
        self.assertEqual(res1.clinical_alerts, [])
        self.assertEqual(res1.suggested_order_ids, ["a1", "a2"])

        plain_fence = '```\n{"suggested_order_ids": ["a2", "a1"], "overall_assessment": "OK", "priority_recommendation": "First a2", "clinical_alerts": ["Alert"]}\n```\ntrailing'
        with patch("queue_advisor.get_llm", return_value=make_resp(plain_fence)):
            res2 = queue_advisor.analyze_doctor_queue(q)
        self.assertEqual(res2.suggested_order_ids, ["a2", "a1"])
        self.assertEqual(res2.clinical_alerts, ["Alert"])


class TriagePart5Tests(unittest.TestCase):
    def test_parse_llm_output_lowercase_urgency_and_missing_fields(self):
        fb = triage.TriageAssessResult(
            urgency="URGENT",
            confidence=0.72,
            rationale="Fallback rationale",
            suggested_specialty="Cardiology",
            red_flags=["Chest pain"],
            ai_powered=False,
        )
        parsed = triage._parse_llm_output(json.dumps({"urgency": "routine"}), fb)
        self.assertEqual(parsed.urgency, "ROUTINE")
        self.assertTrue(parsed.ai_powered)
        self.assertEqual(parsed.rationale, "Fallback rationale")
        self.assertEqual(parsed.suggested_specialty, "Cardiology")

    def test_assess_triage_exact_prompts_and_all_warning_exception_logs(self):
        req = triage.TriageAssessRequest(
            chief_complaint="Mild headache",
            symptoms=[],
            duration_days=2,
            pain_level=3,
            fever=False,
            chest_pain=False,
            shortness_of_breath=False,
        )
        captured = []

        def make_resp(text):
            def _fn(msgs):
                captured.append(msgs)
                return _ai_msg(text)
            return _make_llm(_fn)

        valid_json = json.dumps({
            "urgency": "ROUTINE",
            "confidence": 0.85,
            "rationale": "Mild symptoms",
            "suggested_specialty": "General Medicine",
            "red_flags": [],
        })
        with patch("triage._get_llm", return_value=make_resp(valid_json)):
            res = triage.assess_triage(req)
        self.assertTrue(res.ai_powered)
        self.assertEqual(captured[-1][0].content, triage._SYSTEM_PROMPT.replace("{{", "{").replace("}}", "}"))
        self.assertEqual(
            captured[-1][1].content,
            "Chief complaint: Mild headache\n"
            "Symptoms reported: (none listed)\n"
            "Duration (days): 2\n"
            "Pain level (0-10): 3\n"
            "Fever: no\n"
            "Chest pain reported: no\n"
            "Shortness of breath reported: no\n\n"
            "Return the JSON object described in the system message.",
        )

        with patch("triage._get_llm", return_value=make_resp("   ")), \
             self.assertLogs("pulsecare.triage", level="WARNING") as cm_empty:
            res_empty = triage.assess_triage(req)
        self.assertFalse(res_empty.ai_powered)
        self.assertIn("LLM returned empty content, using deterministic fallback", cm_empty.output[0])

        raw_250 = "Z" * 250
        with patch("triage._get_llm", return_value=make_resp(raw_250)), \
             self.assertLogs("pulsecare.triage", level="WARNING") as cm_bad:
            res_bad = triage.assess_triage(req)
        self.assertFalse(res_bad.ai_powered)
        expected_slice = repr("Z" * 200)
        self.assertIn(
            f"LLM output could not be parsed as JSON, using deterministic fallback. First 200 chars of raw output: {expected_slice}",
            cm_bad.output[0],
        )

        def boom(_):
            raise RuntimeError("E" * 350)

        with patch("triage._get_llm", return_value=_make_llm(boom)), \
             self.assertLogs("pulsecare.triage", level="ERROR") as cm_exc:
            res_exc = triage.assess_triage(req)
        self.assertFalse(res_exc.ai_powered)
        self.assertIn(
            f"AI triage call failed (RuntimeError: {'E' * 300}) — using deterministic fallback",
            cm_exc.output[0],
        )


class GraphPart5Tests(unittest.TestCase):
    def test_transcript_turn_parsing_formatting_and_chunk_boundaries(self):
        turns = graph._parse_transcript_turns("  plain   text  \r\n[09:00] Doctor: Ok  ")
        self.assertEqual(turns[0], {"time": "", "speaker": "", "role": "", "text": "plain text"})
        self.assertEqual(graph._format_turn(turns[0]), "plain text")
        self.assertEqual(
            graph._format_turn({"time": "09:00", "speaker": "", "role": "", "text": "Plain"}),
            "[09:00] Plain",
        )

        self.assertEqual(graph._split_transcript_chunks("a" * 20, max_chars=20), ["a" * 20])
        oversized = "word1 word2 word3   word4"
        chunks = graph._split_transcript_chunks(oversized, max_chars=11)
        self.assertEqual(chunks, ["word1 word2", "word3  ", "word4"])
        multi = "\n".join(["line1 is ten", "line2 is ten"])
        self.assertEqual(graph._split_transcript_chunks(multi, max_chars=12), ["line1 is ten", "line2 is ten"])

    def test_extractive_condense_scoring_tie_break_and_parse_bullets(self):
        t_lines = "\n".join([
            "[00:01] Patient (PATIENT): ok",
            "[00:02] Patient (PATIENT): " + ("a" * 24),
            "[00:03] Patient (PATIENT): why?",
            "[00:04] Doctor (DOCTOR): hello",
            "[00:05] Patient (PATIENT): age 42",
            "[00:06] Patient (PATIENT): pain",
        ])
        condensed, points = graph._extractive_condense(t_lines, max_points=4)
        self.assertEqual(len(points), 4)
        self.assertEqual(
            points,
            [
                "Patient (PATIENT): " + ("a" * 24),
                "Patient (PATIENT): why?",
                "Patient (PATIENT): age 42",
                "Patient (PATIENT): pain",
            ],
        )
        self.assertEqual(condensed, "\n".join(f"- {p}" for p in points))

        bullets = graph._parse_bullets("```\r\n- Bullet one\r\n\r\n* Bullet two\r\n```\r\n", max_points=5)
        self.assertEqual(bullets, ["Bullet one", "Bullet two"])

    def test_clean_and_normalize_needs_ai_and_prefix_merge_boundaries(self):
        empty_res = graph.clean_and_normalize_transcript({})
        self.assertEqual(
            empty_res,
            {
                "cleaned_transcript": "",
                "condensed_transcript": "",
                "key_points": [],
                "needs_ai_synthesis": False,
            },
        )
        for field in ("doctor_notes", "clinician_observations", "clinician_prescribed_actions", "clinician_follow_up"):
            self.assertTrue(graph.clean_and_normalize_transcript({field: "x"})["needs_ai_synthesis"], field)

        t1_dot = "[00:01] A (PATIENT): abcd\n[00:02] A (PATIENT): abcd extended\n"
        res1 = graph.clean_and_normalize_transcript({"transcript": t1_dot})
        self.assertEqual(res1["cleaned_transcript"], "[00:02] A (PATIENT): abcd extended")

        # Same timestamp for same-minute merge boundary: 139 + 140 + 1 == 280 merges; 281 does not
        base_139_bang = "x" * 138 + "!"
        base_140 = "y" * 140
        res_merge_280 = graph.clean_and_normalize_transcript({
            "transcript": f"[00:01] P (PATIENT): {base_139_bang}\n[00:01] P (PATIENT): {base_140}"
        })
        self.assertEqual(
            res_merge_280["cleaned_transcript"],
            f"[00:01] P (PATIENT): {base_139_bang} {base_140}",
        )

        res_nomerge_281 = graph.clean_and_normalize_transcript({
            "transcript": f"[00:01] P (PATIENT): {base_139_bang}\n[00:01] P (PATIENT): {'y' * 141}"
        })
        self.assertEqual(len(res_nomerge_281["cleaned_transcript"].splitlines()), 2)

        res_punct = graph.clean_and_normalize_transcript({
            "transcript": "[00:01] P (PATIENT): One.\n[00:01] P (PATIENT): Two\n[00:01] P (PATIENT): Three"
        })
        self.assertEqual(res_punct["cleaned_transcript"], "[00:01] P (PATIENT): One. Two. Three")

    def test_condense_and_map_reduce_condense_boundaries_and_warnings(self):
        self.assertEqual(graph.map_reduce_condense_transcript({}), {"condensed_transcript": "", "key_points": []})
        self.assertEqual(graph.condense_transcript({}), {"condensed_transcript": "", "key_points": []})

        lines = [f"[00:0{i}] Doctor (DOCTOR): pain symptom {i}" for i in range(1, 9)]
        exact_short = ("\n".join(lines))[: graph.SHORT_TRANSCRIPT_CHAR_THRESHOLD]
        with patch("graph.get_llm", side_effect=AssertionError("LLM must not be called at threshold")):
            short_res = graph.condense_transcript({"cleaned_transcript": exact_short})
        self.assertEqual(len(short_res["key_points"]), 6)

        long_single = "\n".join(
            [f"[00:{i:02d}] Doctor (DOCTOR): detailed symptom review item number {i}" for i in range(1, 60)]
        )[: graph.SHORT_TRANSCRIPT_CHAR_THRESHOLD + 200]

        with patch("graph.get_llm", return_value=_make_llm(lambda _: _ai_msg("\n".join(f"- Point {i}" for i in range(1, 9))))):
            long_res = graph.condense_transcript({"cleaned_transcript": long_single})
        self.assertEqual(len(long_res["key_points"]), 6)
        self.assertEqual(long_res["condensed_transcript"], "\n".join(f"- Point {i}" for i in range(1, 7)))

        with patch("graph.get_llm", return_value=_make_llm(lambda _: _ai_msg("```"))):
            fb_bullets = graph.condense_transcript({"cleaned_transcript": long_single})
        self.assertEqual(len(fb_bullets["key_points"]), 6)

        def raise_boom(_):
            raise RuntimeError("boom")

        with patch("graph.get_llm", return_value=_make_llm(raise_boom)), \
             self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm_cond:
            fb_err = graph.condense_transcript({"cleaned_transcript": long_single})
        self.assertEqual(len(fb_err["key_points"]), 6)
        self.assertIn("Transcript condensation failed (boom); falling back to extractive condensation", cm_cond.output[0])

        huge = "\n".join(
            [f"[01:{i:02d}] Patient (PATIENT): recurring chest fever symptom check {i} line padding words" for i in range(1, 90)]
        )
        self.assertGreater(len(graph._split_transcript_chunks(huge, max_chars=graph.CHUNK_MAX_CHARS)), 1)

        mr_calls = []

        def mr_fn(msgs):
            mr_calls.append(msgs)
            if "Segment Notes:" in msgs[-1].content:
                return _ai_msg("\n".join(f"- Merged {i}" for i in range(1, 10)))
            return _ai_msg(f"- Fact from chunk {len(mr_calls)}")

        with patch("graph.get_llm", return_value=_make_llm(mr_fn)):
            mr_res = graph.map_reduce_condense_transcript({"cleaned_transcript": huge})
        self.assertEqual(len(mr_res["key_points"]), 7)
        self.assertEqual(mr_res["condensed_transcript"], "\n".join(f"- Merged {i}" for i in range(1, 8)))
        self.assertIn("Patient: Patient\nDoctor: Doctor\nChief Complaint: Teleconsultation follow-up", mr_calls[-1][1].content)
        self.assertIn("Segment 1:\n- Fact from chunk 1\n\nSegment 2:\n- Fact from chunk 2", mr_calls[-1][1].content)

        with patch("graph.get_llm", return_value=_make_llm(lambda _: _ai_msg("   "))), \
             self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm_mr1:
            graph.map_reduce_condense_transcript({"cleaned_transcript": huge})
        self.assertIn(
            "Map-reduce transcript condensation failed (Empty map output); falling back to extractive condensation",
            cm_mr1.output[0],
        )

        def bad_reduce(msgs):
            if "Segment Notes:" in msgs[-1].content:
                return _ai_msg("```\n```")
            return _ai_msg("- Valid map fact")

        with patch("graph.get_llm", return_value=_make_llm(bad_reduce)), \
             self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm_mr2:
            graph.map_reduce_condense_transcript({"cleaned_transcript": huge})
        self.assertIn(
            "Map-reduce transcript condensation failed (No reduced bullet points parsed); falling back to extractive condensation",
            cm_mr2.output[0],
        )

    def test_synthesis_guardrails_and_full_graph_routes(self):
        det_comm = graph._deterministic_communication_summary({"key_points": ["K1", "K2"]})
        self.assertEqual(
            det_comm,
            "Video telehealth consultation conducted between Patient and Doctor regarding 'Teleconsultation follow-up'. "
            "Key discussion highlights: K1; K2.",
        )

        det_synth = graph._deterministic_synthesis({"cleaned_transcript": "Patient spoke"})
        self.assertIn("Visual and symptom assessment conducted over secure telehealth for Teleconsultation follow-up.", det_synth["observations"])
        self.assertIn("Seek immediate emergency medical care if you experience chest tightness", det_synth["follow_up"])

        parsed_ci = graph._parse_summary_response(
            "communication_summary: Line 1\nobservations: Obs 1\ndoctor_advice: Adv 1\nprescribed_actions: Act 1\nfollow_up: Fu 1",
            {},
        )
        self.assertEqual(parsed_ci["observations"], "Obs 1")
        parsed_partial = graph._parse_summary_response("communication_summary: Only comm", {})
        self.assertEqual(parsed_partial["observations"], "")
        self.assertEqual(parsed_partial["doctor_advice"], "")
        self.assertEqual(parsed_partial["prescribed_actions"], "")
        self.assertEqual(parsed_partial["follow_up"], "")

        syn_calls = []

        def syn_fn(msgs):
            syn_calls.append(msgs)
            return _ai_msg("communication_summary: Partial summary")

        with patch("graph.get_llm", return_value=_make_llm(syn_fn)):
            syn_res = graph.synthesize_clinical_summary({"cleaned_transcript": "Dialogue", "needs_ai_synthesis": True})
        self.assertEqual(
            syn_calls[0][1].content,
            "Patient: Patient\nDoctor: Doctor\nChief Complaint: Teleconsultation follow-up\n"
            "Clinician Observations / Vitals: (none recorded)\nDoctor Notes / Advice: (none recorded)\n"
            "Prescribed Actions: (none recorded)\nFollow-Up Plan: (none recorded)\n"
            "Condensed Consultation Dialogue:\nDialogue\n\nReturn JSON:",
        )
        self.assertTrue(syn_res["observations"].startswith("Visual and symptom assessment"))

        def syn_boom(_):
            raise ValueError("syn fail")

        with patch("graph.get_llm", return_value=_make_llm(syn_boom)), \
             self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm_syn:
            graph.synthesize_clinical_summary({"cleaned_transcript": "Dialogue", "needs_ai_synthesis": True})
        self.assertIn(
            "Consolidated consultation synthesis failed (syn fail); using deterministic fallback",
            cm_syn.output[0],
        )

        self.assertFalse(graph._contains_unverified_vitals("BP 120 / 80 mmHg", "bp 120/80 mmhg"))
        self.assertTrue(graph._contains_unverified_vitals("BP 140/90 mmHg", "bp 120/80 mmhg"))

        g1 = graph.verify_and_enforce_guardrails({
            "cleaned_transcript": "Hi",
            "observations": "BP 180/110",
            "communication_summary": "```JSON\nSummary line\n```",
            "key_points": ["K1", "K2"],
            "condensed_transcript": "",
        })
        self.assertEqual(g1["condensed_transcript"], "- K1\n- K2")
        self.assertEqual(g1["communication_summary"], "Summary line\n\nKey Takeaways:\n• K1\n• K2")

        for existing in ("Done\nKey Takeaways:\n- x", "Done\n- already", "Key discussion highlights: x"):
            gk = graph.verify_and_enforce_guardrails({
                "cleaned_transcript": "Hi",
                "communication_summary": existing,
                "key_points": ["K1"],
            })
            self.assertNotIn("• K1", gk["communication_summary"])

        # Compiled consultation_graph routing: skip_empty & map_reduce_condense
        with patch("graph.get_llm", return_value=None):
            empty_out = graph.consultation_graph.invoke({})
        self.assertEqual(empty_out["condensed_transcript"], "")
        self.assertEqual(empty_out["follow_up"], "")

        huge_t = "\n".join(
            [f"[01:{i:02d}] Patient (PATIENT): persistent fever chest cough issue {i} additional details here" for i in range(1, 90)]
        )

        def full_graph_llm(msgs):
            user_txt = msgs[-1].content
            if "Return JSON:" in user_txt:
                return _ai_msg(json.dumps({
                    "communication_summary": "Summary over telehealth",
                    "key_points": ["Fever", "Cough"],
                    "observations": "Mild fever",
                    "doctor_advice": "Hydrate",
                    "prescribed_actions": "Rest",
                    "follow_up": "Follow up in 2 days",
                }))
            return _ai_msg("- Condensed clinical point")

        with patch("graph.get_llm", return_value=_make_llm(full_graph_llm)):
            mr_out = graph.consultation_graph.invoke({"transcript": huge_t, "chief_complaint": "Fever"})
        self.assertEqual(mr_out["condensed_transcript"], "- Condensed clinical point")


if __name__ == "__main__":
    unittest.main()

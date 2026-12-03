import json
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from langchain_core.runnables import RunnableLambda

import graph
from main import app


class ConsultationSummaryEndpointTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_summarize_preserves_clinician_fields_when_llm_unavailable(self):
        with patch.object(graph, "get_llm", return_value=None):
            resp = self.client.post(
                "/summarize-consultation",
                json={
                    "patient_name": "Priya Nair",
                    "doctor_name": "Dr. Arun Patel",
                    "chief_complaint": "Persistent dry cough",
                    "transcript": "[10:00] Priya Nair (PATIENT): Dry cough for 4 days.",
                    "doctor_notes": "Warm saline gargles and steam inhalation twice daily.",
                    "observations": "BP 126/82 mmHg, Pulse 76 bpm, Temp 98.8 °F",
                    "prescribed_actions": "Dextromethorphan syrup 10ml bedtime x 5 days",
                    "follow_up": "Clinic reassessment in 5 days or earlier if dyspnea develops",
                },
            )

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["observations"], "BP 126/82 mmHg, Pulse 76 bpm, Temp 98.8 °F")
        self.assertEqual(
            data["doctor_advice"],
            "Warm saline gargles and steam inhalation twice daily.",
        )
        self.assertEqual(
            data["prescribed_actions"],
            ["Dextromethorphan syrup 10ml bedtime x 5 days"],
        )
        self.assertEqual(
            data["follow_up"],
            "Clinic reassessment in 5 days or earlier if dyspnea develops",
        )
        self.assertIn("Priya Nair", data["communication_summary"])
        self.assertIn("Persistent dry cough", data["communication_summary"])
        self.assertEqual(data["condensed_transcript"], "")

    def test_summarize_does_not_fabricate_vitals_or_boilerplate_when_blank(self):
        with patch.object(graph, "get_llm", return_value=None):
            resp = self.client.post(
                "/summarize-consultation",
                json={
                    "patient_name": "Priya Nair",
                    "doctor_name": "Dr. Arun Patel",
                    "chief_complaint": "Dermatology rash review",
                    "transcript": "",
                    "doctor_notes": "",
                    "observations": "",
                    "prescribed_actions": "",
                    "follow_up": "",
                },
            )

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["observations"], "")
        self.assertEqual(data["doctor_advice"], "")
        self.assertEqual(data["prescribed_actions"], [])
        self.assertNotIn("120/80", data["observations"])
        self.assertNotIn("74 bpm", data["observations"])
        self.assertNotIn("Thank you for joining", data["communication_summary"])

    def test_clinician_inputs_survive_conflicting_llm_generation(self):
        fake_llm = RunnableLambda(
            lambda _input: (
                "DOCTOR_ADVICE: AI attempted to overwrite notes\n"
                "PRESCRIBED_ACTIONS: AI attempted to overwrite medications"
            )
        )
        with patch.object(graph, "get_llm", return_value=fake_llm):
            resp = self.client.post(
                "/summarize-consultation",
                json={
                    "patient_name": "Samir Rao",
                    "doctor_name": "Dr. Neha Verma",
                    "chief_complaint": "Elevated morning glucose",
                    "transcript": "[09:15] Samir Rao (PATIENT): Fasting glucose 168 mg/dL.",
                    "doctor_notes": "Continue metformin 500mg BID with meals.",
                    "observations": "Home glucometer fasting 168 mg/dL",
                    "prescribed_actions": "HbA1c lab panel prior to next visit",
                    "follow_up": "Endocrinology follow-up in 2 weeks",
                },
            )

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["observations"], "Home glucometer fasting 168 mg/dL")
        self.assertEqual(data["doctor_advice"], "Continue metformin 500mg BID with meals.")
        self.assertEqual(data["prescribed_actions"], ["HbA1c lab panel prior to next visit"])
        self.assertEqual(data["follow_up"], "Endocrinology follow-up in 2 weeks")

    def test_transcript_cleaning_strips_filler_and_speech_stutter_duplicates(self):
        noisy_transcript = "\n".join([
            "[10:00] Priya Nair (PATIENT): Hello doctor",
            "[10:00] Priya Nair (PATIENT): can you hear me?",
            "[10:01] Priya Nair (PATIENT): I have had a cough",
            "[10:01] Priya Nair (PATIENT): I have had a cough and mild fever for 3 days.",
            "[10:01] Priya Nair (PATIENT): I have had a cough and mild fever for 3 days.",
            "[10:02] Dr. Arun Patel (DOCTOR): um",
            "[10:02] Dr. Arun Patel (DOCTOR): Stay hydrated and take acetaminophen 500mg if fever rises.",
        ])
        cleaned_state = graph.clean_and_normalize_transcript({
            "patient_name": "Priya Nair",
            "doctor_name": "Dr. Arun Patel",
            "chief_complaint": "Cough and fever",
            "transcript": noisy_transcript,
            "doctor_notes": "",
            "clinician_observations": "",
            "clinician_prescribed_actions": "",
            "clinician_follow_up": "",
            "cleaned_transcript": "",
            "condensed_transcript": "",
            "key_points": [],
            "needs_ai_synthesis": False,
            "communication_summary": None,
            "observations": None,
            "doctor_advice": None,
            "prescribed_actions": None,
            "follow_up": None,
            "safety_disclaimer": None,
        })
        cleaned = cleaned_state["cleaned_transcript"]
        self.assertNotIn("Hello doctor", cleaned)
        self.assertNotIn("can you hear me", cleaned)
        self.assertNotIn(": um", cleaned)
        self.assertEqual(cleaned.count("I have had a cough and mild fever for 3 days."), 1)
        self.assertIn("acetaminophen 500mg", cleaned)

    def test_long_transcript_routes_to_map_reduce_and_blocks_hallucinated_vitals(self):
        # Build a long transcript (> 2800 chars) to exercise map_reduce_condense_transcript
        long_lines = [
            f"[10:{i % 60:02d}] Patient (PATIENT): Persistent frontal headache episode {i} with photophobia lasting 2 days."
            for i in range(45)
        ]
        long_lines.append("[10:50] Dr. Patel (DOCTOR): Avoid screens, rest in a dark room, and return if vision worsens.")
        long_transcript = "\n".join(long_lines)

        call_count = {"n": 0}

        def fake_model(prompt_value):
            call_count["n"] += 1
            text = str(prompt_value)
            if "Condensed Clinical Bullets" in text or "Optimal Condensed Points" in text or "Concise Clinical Bullets" in text:
                return "- Patient reported frontal headache with photophobia for 2 days.\n- Doctor advised screen avoidance and dark-room rest."
            # Deliberately include unverified BP 120/80 in observations to verify guardrail blocks it
            return json.dumps({
                "communication_summary": "Patient discussed a 2-day frontal headache with photophobia; clinician advised rest and reduced screen exposure.",
                "key_points": [
                    "Frontal headache with photophobia lasting 2 days",
                    "Advised dark-room rest and reduced screen time",
                ],
                "observations": "BP 120/80 mmHg, Pulse 74 bpm; alert during video assessment.",
                "doctor_advice": "Avoid bright screens and rest in a quiet dark room.",
                "prescribed_actions": ["Maintain hydration and headache diary."],
                "follow_up": "Return if vision changes or severe neck stiffness occur.",
            })

        with patch.object(graph, "get_llm", return_value=RunnableLambda(fake_model)):
            resp = self.client.post(
                "/summarize-consultation",
                json={
                    "patient_name": "Alex Rivera",
                    "doctor_name": "Dr. Patel",
                    "chief_complaint": "Frontal headache",
                    "transcript": long_transcript,
                    "doctor_notes": "",
                    "observations": "",
                    "prescribed_actions": "",
                    "follow_up": "",
                },
            )

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertGreaterEqual(call_count["n"], 3)
        self.assertNotIn("Key Takeaways:", data["communication_summary"])
        self.assertIn("frontal headache with photophobia", data["communication_summary"].lower())
        self.assertEqual(data["prescribed_actions"], ["Maintain hydration and headache diary."])
        self.assertEqual(
            data["safety_disclaimer"],
            "AI-generated consultation summary. This is not a substitute for professional medical judgment.",
        )
        # Guardrail must strip fabricated vitals (120/80, 74 bpm) that never appeared in transcript
        self.assertNotIn("120/80", data["observations"])
        self.assertNotIn("74 bpm", data["observations"])

    def test_a_short_conversation_bypasses_condensation_and_passes_full_dialogue(self):
        short_transcript = (
            "[09:00] Patient (PATIENT): Bilateral forehead pressure headache for 4 days, pain 5/10.\n"
            "[09:01] Doctor (DOCTOR): Increase water intake, take screen breaks, follow up in 3 days."
        )
        captured_prompts = []

        def fake_model(prompt_value):
            captured_prompts.append(str(prompt_value))
            return json.dumps({
                "communication_summary": "The patient reported a 4-day bilateral forehead pressure headache rated 5/10, and the doctor advised hydration, screen breaks, and a 3-day follow-up.",
                "key_points": [
                    "Bilateral forehead pressure headache for 4 days (5/10)",
                    "Advised hydration and regular screen breaks",
                    "Follow up in 3 days",
                ],
                "observations": "Patient reports 4-day bilateral forehead headache rated 5/10.",
                "doctor_advice": "Increase water intake and take regular screen breaks.",
                "prescribed_actions": ["Increase water intake", "Take regular screen breaks"],
                "follow_up": "Update in 3 days.",
            })

        with patch.object(graph, "get_llm", return_value=RunnableLambda(fake_model)):
            resp = self.client.post(
                "/summarize-consultation",
                json={"chief_complaint": "Headache", "transcript": short_transcript},
            )

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(captured_prompts), 1)
        self.assertIn("Bilateral forehead pressure headache for 4 days, pain 5/10.", captured_prompts[0])
        self.assertIn("Increase water intake, take screen breaks, follow up in 3 days.", captured_prompts[0])
        data = resp.json()
        self.assertNotIn("Key Takeaways:", data["communication_summary"])
        self.assertIsInstance(data["prescribed_actions"], list)

    def test_b_long_conversation_runs_map_reduce_and_feeds_bullets_to_synthesis(self):
        long_lines = [
            f"[10:{i % 60:02d}] Patient (PATIENT): Unusual tiredness and post-meal bloating episode {i} for 3 weeks."
            for i in range(45)
        ]
        long_transcript = "\n".join(long_lines)
        synthesis_prompts = []

        def fake_model(prompt_value):
            text = str(prompt_value)
            if "Concise Clinical Bullets" in text or "Optimal Condensed Points" in text:
                return "- 3-week tiredness and post-meal bloating.\n- Recommend in-person assessment."
            synthesis_prompts.append(text)
            return json.dumps({
                "communication_summary": "Patient reported 3 weeks of tiredness and post-meal bloating; clinician recommended an in-person assessment.",
                "key_points": ["3-week tiredness", "Post-meal bloating", "In-person assessment advised"],
                "observations": "Patient reports 3-week tiredness and bloating.",
                "doctor_advice": "Arrange an in-person clinical assessment.",
                "prescribed_actions": ["Arrange in-person clinical assessment"],
                "follow_up": "Review after clinical assessment.",
            })

        with patch.object(graph, "get_llm", return_value=RunnableLambda(fake_model)):
            resp = self.client.post(
                "/summarize-consultation",
                json={"chief_complaint": "Tiredness", "transcript": long_transcript},
            )

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(synthesis_prompts), 1)
        self.assertIn("- 3-week tiredness and post-meal bloating.", synthesis_prompts[0])
        self.assertNotIn("episode 44", synthesis_prompts[0])

    def test_c_boundary_2800_vs_2801_routing(self):
        exact_2800 = "A" * 2800
        exact_2801 = "A" * 2801
        self.assertEqual(graph.route_transcript_compression({"cleaned_transcript": exact_2800}), "direct_synthesis")
        self.assertEqual(graph.route_transcript_compression({"cleaned_transcript": exact_2801}), "map_reduce_condense")

    def test_d_missing_llm_configuration_uses_logged_deterministic_fallback(self):
        with patch.object(graph, "get_llm", return_value=None):
            with self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm:
                resp = self.client.post(
                    "/summarize-consultation",
                    json={"chief_complaint": "Cough", "transcript": "[10:00] Patient (PATIENT): Dry cough."},
                )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(any("deterministic fallback" in msg.lower() for msg in cm.output))
        self.assertEqual(
            data["safety_disclaimer"],
            "AI-generated consultation summary. This is not a substitute for professional medical judgment.",
        )
        self.assertIsInstance(data["prescribed_actions"], list)

    def test_e_invalid_llm_output_rejected_retried_and_fallback_used(self):
        # 1. Markdown-fenced valid JSON should parse cleanly
        fenced = "```json\n" + json.dumps({
            "communication_summary": "Summary paragraph.",
            "key_points": ["Point 1", "Point 2", "Point 3"],
            "observations": "Headache 4 days.",
            "doctor_advice": "Hydrate.",
            "prescribed_actions": ["Water intake"],
            "follow_up": "3 days.",
        }) + "\n```"
        parsed_ok, err_ok = graph._validate_summary_response(fenced)
        self.assertIsNone(err_ok)
        self.assertEqual(parsed_ok["prescribed_actions"], ["Water intake"])

        # 2. Malformed JSON, missing fields, wrong types, and string prescribed_actions must fail validation
        for bad in [
            "{not valid json",
            json.dumps({"communication_summary": "Only one field"}),
            json.dumps({
                "communication_summary": 123,
                "key_points": ["K1"],
                "observations": "O",
                "doctor_advice": "A",
                "prescribed_actions": [],
                "follow_up": "",
            }),
            json.dumps({
                "communication_summary": "S",
                "key_points": ["K1"],
                "observations": "O",
                "doctor_advice": "A",
                "prescribed_actions": "Should be a list not a string",
                "follow_up": "",
            }),
        ]:
            parsed_bad, err_bad = graph._validate_summary_response(bad)
            self.assertIsNone(parsed_bad)
            self.assertIsNotNone(err_bad)

        # 3. Invalid output triggers controlled retry, then fallback if retry also fails
        calls = {"n": 0}

        def always_invalid_llm(_prompt):
            calls["n"] += 1
            return json.dumps({
                "communication_summary": "S",
                "key_points": ["K1"],
                "observations": "O",
                "doctor_advice": "A",
                "prescribed_actions": "string instead of list",
                "follow_up": "",
            })

        with patch.object(graph, "get_llm", return_value=RunnableLambda(always_invalid_llm)):
            with self.assertLogs("pulsecare.consultation_graph", level="WARNING") as cm:
                resp = self.client.post(
                    "/summarize-consultation",
                    json={"chief_complaint": "Headache", "transcript": "[10:00] Patient (PATIENT): Headache."},
                )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(calls["n"], 2)  # initial + 1 controlled retry
        self.assertTrue(any("retry" in msg.lower() for msg in cm.output))
        self.assertEqual(resp.json()["prescribed_actions"], [])

    def test_f_clinical_accuracy_preserves_negatives_and_blocks_fabricated_vitals(self):
        def fake_model(_prompt):
            return json.dumps({
                "communication_summary": "Patient reported 4-day bilateral headache rated 5/10 with no fever or vomiting.",
                "key_points": [
                    "4-day bilateral forehead pressure headache (5/10)",
                    "No fever, vomiting, or blurred vision",
                    "Eye strain and poor sleep may contribute",
                ],
                "observations": "BP 130/85 mmHg; 4-day bilateral headache, 5/10, no fever or vomiting.",
                "doctor_advice": "Eye strain and dehydration may contribute; avoid repeated unguided pain medication.",
                "prescribed_actions": ["Increase water intake", "Take regular screen breaks"],
                "follow_up": "Update in 3 days or sooner if symptoms worsen.",
            })

        with patch.object(graph, "get_llm", return_value=RunnableLambda(fake_model)):
            resp = self.client.post(
                "/summarize-consultation",
                json={
                    "chief_complaint": "Headache",
                    "transcript": "[09:00] Patient (PATIENT): 4-day headache 5/10, no fever, no vomiting.",
                },
            )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertNotIn("130/85", data["observations"])
        self.assertIn("no fever", data["communication_summary"].lower())
        self.assertIn("5/10", data["communication_summary"])

    def test_g_parse_summary_response_valid_and_retry_recovery(self):
        valid_payload = json.dumps({
            "communication_summary": "Patient had mild sore throat.",
            "key_points": ["Mild sore throat for 2 days"],
            "observations": "Throat mildly erythematous.",
            "doctor_advice": "Warm salt gargles.",
            "prescribed_actions": ["Warm salt gargles twice daily"],
            "follow_up": "Return if fever develops.",
        })
        parsed = graph._parse_summary_response(valid_payload, {})
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["follow_up"], "Return if fever develops.")

        calls = {"n": 0}

        def fail_then_succeed(_prompt):
            calls["n"] += 1
            if calls["n"] == 1:
                return "not valid json"
            return valid_payload

        with patch.object(graph, "get_llm", return_value=RunnableLambda(fail_then_succeed)):
            resp = self.client.post(
                "/summarize-consultation",
                json={"chief_complaint": "Sore throat", "transcript": "[10:00] Patient (PATIENT): Mild sore throat."},
            )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(calls["n"], 2)
        self.assertEqual(resp.json()["follow_up"], "Return if fever develops.")


if __name__ == "__main__":
    unittest.main()

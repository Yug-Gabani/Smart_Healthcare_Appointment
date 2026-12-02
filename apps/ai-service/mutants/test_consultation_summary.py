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
            "Dextromethorphan syrup 10ml bedtime x 5 days",
        )
        self.assertEqual(
            data["follow_up"],
            "Clinic reassessment in 5 days or earlier if dyspnea develops",
        )
        self.assertIn("Priya Nair", data["communication_summary"])
        self.assertIn("Persistent dry cough", data["communication_summary"])
        self.assertIn("Dry cough for 4 days", data["condensed_transcript"])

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
        self.assertEqual(data["prescribed_actions"], "")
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
        self.assertEqual(data["prescribed_actions"], "HbA1c lab panel prior to next visit")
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
                "prescribed_actions": "Maintain hydration and headache diary.",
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
        self.assertIn("Key Takeaways:", data["communication_summary"])
        self.assertIn("Frontal headache with photophobia", data["communication_summary"])
        # Guardrail must strip fabricated vitals (120/80, 74 bpm) that never appeared in transcript
        self.assertNotIn("120/80", data["observations"])
        self.assertNotIn("74 bpm", data["observations"])


if __name__ == "__main__":
    unittest.main()

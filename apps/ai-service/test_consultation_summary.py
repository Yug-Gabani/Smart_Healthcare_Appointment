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


if __name__ == "__main__":
    unittest.main()


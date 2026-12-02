import json
import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import chatbot
import graph
import triage


class DeepKillPart4Tests(unittest.TestCase):
    def test_triage_prompt_bool_and_empty_symptoms(self):
        captured = []

        def _cap(pv):
            captured.append(pv.to_messages())
            return AIMessage(content='{"urgency":"ROUTINE","rationale":"R","suggested_specialty":"General Medicine","red_flags":[],"recommended_actions":["Rest"],"confidence":0.8}')

        with patch.object(triage, "_get_llm", return_value=RunnableLambda(_cap)):
            triage.assess_triage(
                triage.TriageAssessRequest(
                    chief_complaint="Check", symptoms=[], duration_days=1, pain_level=1,
                    fever=False, chest_pain=True, shortness_of_breath=False,
                )
            )
            triage.assess_triage(
                triage.TriageAssessRequest(
                    chief_complaint="Check", symptoms=["cough", "wheeze"], duration_days=1, pain_level=1,
                )
            )
        p1 = captured[0][1].content
        self.assertIn("Symptoms reported: (none listed)", p1)
        self.assertIn("Fever: no", p1)
        self.assertIn("Chest pain reported: yes", p1)
        self.assertIn("Shortness of breath reported: no", p1)
        self.assertIn("Symptoms reported: cough, wheeze", captured[1][1].content)

    def test_chatbot_specialty_filtering_empty_doctors_and_breakdown(self):
        with patch.object(chatbot, "_fetch_backend_json", return_value=[]):
            c_empty, cites_empty = chatbot._build_live_db_context("find doctors", None)
            self.assertIn("Total approved doctors in PulseCare database: 0.", c_empty)
            self.assertIn("Breakdown by specialty: None.", c_empty)
            self.assertEqual(cites_empty[0].snippet, "0 matching approved doctor(s) currently registered in PulseCare.")

        docs = [
            {"fullName": "Dr Card", "specialty": "Cardiology", "hospital": "Apollo", "consultationFee": 500, "rating": 4.9, "openSlotCount": 2},
            {"fullName": "Dr Derm", "specialty": "Dermatology", "hospital": "City", "consultationFee": 300, "rating": 4.5, "openSlotCount": 1},
            {"fullName": "Dr None", "specialty": None},
        ]
        with patch.object(chatbot, "_fetch_backend_json", return_value=docs):
            c_card, cites_card = chatbot._build_live_db_context("find cardio doctor", None)
            self.assertIn("Breakdown by specialty: Cardiology: 1, Dermatology: 1, Unknown: 1.", c_card)
            self.assertIn("Doctors matching 'Cardiology': 1.", c_card)
            self.assertIn("- Dr Card | Specialty: Cardiology | Hospital: Apollo | Fee: ₹500 | Rating: 4.9 | Open slots: 2", c_card)
            self.assertNotIn("Dr Derm", c_card)
            self.assertNotIn("Dr None", c_card)
            self.assertEqual(cites_card[0].section, "Cardiology")

    def test_graph_synthesize_prompts_and_partial_json_fallbacks(self):
        base = {
            "patient_name": "Ali", "doctor_name": "Dr. Z", "chief_complaint": "Fever",
            "transcript": "", "doctor_notes": "Hydrate well", "clinician_observations": "Temp 100F",
            "clinician_prescribed_actions": "Paracetamol", "clinician_follow_up": "Review in 2d",
            "cleaned_transcript": "Pat (PATIENT): Fever.", "condensed_transcript": "- Condensed Fever",
            "key_points": ["Fever bullet"], "needs_ai_synthesis": True,
            "communication_summary": None, "observations": None, "doctor_advice": None,
            "prescribed_actions": None, "follow_up": None, "safety_disclaimer": None,
        }

        prompts = []

        def _cap_syn(pv):
            prompts.append(pv.to_messages()[1].content)
            return AIMessage(content=json.dumps({
                "communication_summary": "",
                "key_points": [],
                "observations": "",
                "doctor_advice": "",
                "prescribed_actions": "",
                "follow_up": "",
            }))

        with patch.object(graph, "get_llm", return_value=RunnableLambda(_cap_syn)):
            # 1) condensed_transcript prioritized + all clinician fields populated + empty LLM values fall back cleanly
            res1 = graph.synthesize_clinical_summary(base)
            self.assertIn("Patient: Ali", prompts[0])
            self.assertIn("Doctor: Dr. Z", prompts[0])
            self.assertIn("Chief Complaint: Fever", prompts[0])
            self.assertIn("Clinician Observations / Vitals: Temp 100F", prompts[0])
            self.assertIn("Doctor Notes / Advice: Hydrate well", prompts[0])
            self.assertIn("Prescribed Actions: Paracetamol", prompts[0])
            self.assertIn("Follow-Up Plan: Review in 2d", prompts[0])
            self.assertIn("- Condensed Fever", prompts[0])
            self.assertIn("Video telehealth consultation conducted between Ali and Dr. Z", res1["communication_summary"])
            self.assertEqual(res1["key_points"], ["Fever bullet"])
            self.assertEqual(res1["observations"], "Temp 100F")
            self.assertEqual(res1["doctor_advice"], "Hydrate well")
            self.assertEqual(res1["prescribed_actions"], "Paracetamol")
            self.assertEqual(res1["follow_up"], "Review in 2d")

            # 2) cleaned_transcript fallback when condensed_transcript empty
            graph.synthesize_clinical_summary({**base, "condensed_transcript": ""})
            self.assertIn("Pat (PATIENT): Fever.", prompts[1])

            # 3) "(no transcript captured)" when both condensed and cleaned empty
            graph.synthesize_clinical_summary({**base, "condensed_transcript": "", "cleaned_transcript": ""})
            self.assertIn("(no transcript captured)", prompts[2])


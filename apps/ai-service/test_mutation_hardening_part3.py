import json
import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import chatbot
import graph
import history_summary
import queue_advisor
import triage


class PromptTemplatesAndDeepBranchKillers(unittest.TestCase):
    def test_chatbot_all_specialty_stems_null_fields_and_prompt_content(self):
        # All 17 stems + uppercase insensitivity
        expected_map = {
            "CARDIO": "Cardiology",
            "heart care": "Cardiology",
            "derma clinic": "Dermatology",
            "skin itch": "Dermatology",
            "neuro exam": "Neurology",
            "ortho visit": "Orthopedics",
            "bone fracture": "Orthopedics",
            "pediat care": "Pediatrics",
            "child fever": "Pediatrics",
            "psych consult": "Psychiatry",
            "mental wellness": "Psychiatry",
            "ent doctor": "ENT",
            "ear pain": "ENT",
            "gynec clinic": "Gynecology",
            "ophthalm exam": "Ophthalmology",
            "eye check": "Ophthalmology",
            "general check": "General Medicine",
        }
        for q, spec in expected_map.items():
            self.assertEqual(chatbot._extract_specialty_hint(q), spec)

        # Auth header propagation, null fields formatting, and appointments >5 slicing
        seen_calls = []

        def _fake_fetch(path, auth_header=None):
            seen_calls.append((path, auth_header))
            if path == "/api/v1/doctors":
                return [
                    {"fullName": "Dr Null", "specialty": None, "hospital": None, "consultationFee": None, "rating": None},
                    {"fullName": "Dr Bare"},
                ]
            if path.startswith("/api/v1/hospitals"):
                return {"content": [{"name": "H1", "city": "", "state": ""}]}
            if path.startswith("/api/v1/pharmacy"):
                return {"content": [{"name": "MedX"}]}
            if path == "/api/v1/appointments":
                return [{"doctorName": f"D{i}", "doctorSpecialty": "S", "status": "BOOKED", "slotAt": f"T{i}"} for i in range(7)]
            return None

        with patch.object(chatbot, "_fetch_backend_json", side_effect=_fake_fetch):
            ctx, cites = chatbot._build_live_db_context(
                "find doctor hospital medicine my booking",
                auth_header="Bearer secret-jwt",
            )
            self.assertEqual(
                seen_calls,
                [
                    ("/api/v1/doctors", "Bearer secret-jwt"),
                    ("/api/v1/hospitals/public/search?size=8", None),
                    ("/api/v1/pharmacy/medicines?size=10", None),
                    ("/api/v1/appointments", "Bearer secret-jwt"),
                ],
            )
            self.assertIn("Breakdown by specialty: Unknown: 2.", ctx)
            self.assertIn("- Dr Null | Specialty: None | Hospital: N/A | Fee: N/A | Rating: None | Open slots: 0", ctx)
            self.assertIn("- Dr Bare | Specialty: None | Hospital: N/A | Fee: N/A | Rating: N/A | Open slots: 0", ctx)
            self.assertIn("- H1 (, )", ctx)
            self.assertIn("- MedX | Price: ₹N/A | Stock: N/A", ctx)
            self.assertIn("YOUR LIVE APPOINTMENTS (7 total):", ctx)
            self.assertIn("D4", ctx)
            self.assertNotIn("D5", ctx)
            self.assertEqual(cites[-1].snippet, "You currently have 7 appointment(s) on record.")

        # _generate_reply system prompt verification (live_context + kb_context + strict rules)
        seen_msgs = []

        def _cap_reply(msgs):
            seen_msgs.append(msgs)
            return AIMessage(content="Exact reply")

        with patch.object(chatbot, "_build_live_db_context", return_value=("LIVE_CTX_MARKER", [chatbot.Citation(title="LiveT", section="LiveS")])), \
             patch.object(chatbot, "get_llm", return_value=RunnableLambda(_cap_reply)):
            chatbot._generate_reply("how to book doctor", [], auth_header=None)
            sys_txt = seen_msgs[0][0].content
            self.assertIn("PulseCare Assistant", sys_txt)
            self.assertIn("LIVE_CTX_MARKER", sys_txt)
            self.assertIn("VERIFIED PULSECARE WORKFLOWS:", sys_txt)
            self.assertIn("PulseCare Appointment Booking & Payment", sys_txt)

    def test_triage_queue_and_history_llm_prompts(self):
        # triage prompt check
        tri_msgs = []

        def _cap_tri(pv):
            tri_msgs.append(pv.to_messages())
            return AIMessage(content='{"urgency":"ROUTINE","rationale":"R","suggested_specialty":"General Medicine","red_flags":[],"recommended_actions":["Rest"],"confidence":0.8}')

        with patch.object(triage, "_get_llm", return_value=RunnableLambda(_cap_tri)):
            triage.assess_triage(
                triage.TriageAssessRequest(
                    chief_complaint="Cough", symptoms=["dry"], duration_days=2, pain_level=3,
                    fever=True, chest_pain=False, shortness_of_breath=True,
                )
            )
            self.assertIn("clinical triage assistant", tri_msgs[0][0].content)
            self.assertIn("Fever: yes", tri_msgs[0][1].content)
            self.assertIn("Shortness of breath reported: yes", tri_msgs[0][1].content)

        # queue_advisor prompt check
        qa_msgs = []

        def _cap_qa(pv):
            qa_msgs.append(pv.to_messages())
            return AIMessage(content='{"overall_assessment":"OK","priority_recommendation":"Go","suggested_order_ids":["1"],"clinical_alerts":[]}')

        with patch.object(queue_advisor, "_factory_get_llm", return_value=RunnableLambda(_cap_qa)):
            queue_advisor.analyze_doctor_queue(
                [queue_advisor.QueuePatientItem(id="1", patient_id="P1", patient_name="Alice", chief_complaint="Pain", urgency="URG", slot="10:00", mode="VID")],
                doctor_name="Dr. Mehta",
            )
            self.assertIn("Hospital Emergency Medical Director", qa_msgs[0][0].content)
            self.assertIn("Attending Clinician: Dr. Mehta", qa_msgs[0][1].content)
            self.assertIn("Slot: 10:00 | Mode: VID", qa_msgs[0][1].content)

        # history_summary prompt check + [:10] slicing
        hs_msgs = []

        def _cap_hs(pv):
            hs_msgs.append(pv.to_messages())
            return AIMessage(content='{"plain_language_summary":"Brief","key_highlights":["H1"]}')

        req12 = history_summary.PatientHistorySummaryRequest(
            patient_name="Rita",
            patient_age=50,
            patient_gender="FEMALE",
            blood_group="A+",
            allergies="Sulfa",
            conditions="Diabetes",
            current_complaint="Fatigue",
            past_visits=[history_summary.PastVisitItem(date=f"V{i}", doctor_name="D", specialty="Gen") for i in range(12)],
            questionnaires=[history_summary.QuestionnaireItem(date=f"Q{i}", chief_complaint="Tired") for i in range(12)],
        )
        with patch.object(history_summary, "_factory_get_llm", return_value=RunnableLambda(_cap_hs)):
            history_summary.summarize_patient_history(req12)
            self.assertIn("clinical pre-visit briefing assistant", hs_msgs[0][0].content)
            user_txt = hs_msgs[0][1].content
            self.assertIn("Blood Group: A+", user_txt)
            self.assertIn("V9", user_txt)
            self.assertNotIn("V10", user_txt)
            self.assertIn("Q9", user_txt)
            self.assertNotIn("Q10", user_txt)

    def test_graph_deep_branches_clean_condense_synthesis_and_guardrails(self):
        # Empty transcript with each clinician field individually setting needs_ai_synthesis
        base = {
            "patient_name": "P", "doctor_name": "D", "chief_complaint": "",
            "transcript": "", "doctor_notes": "", "clinician_observations": "",
            "clinician_prescribed_actions": "", "clinician_follow_up": "",
            "cleaned_transcript": "", "condensed_transcript": "", "key_points": [],
            "needs_ai_synthesis": False, "communication_summary": None, "observations": None,
            "doctor_advice": None, "prescribed_actions": None, "follow_up": None, "safety_disclaimer": None,
        }
        self.assertFalse(graph.clean_and_normalize_transcript(base)["needs_ai_synthesis"])
        for field in ("doctor_notes", "clinician_observations", "clinician_prescribed_actions", "clinician_follow_up"):
            self.assertTrue(graph.clean_and_normalize_transcript({**base, field: "Value"})["needs_ai_synthesis"])

        # Same-speaker stutter boundary (len == 4 replaced vs len == 3 kept) & adjacent merge boundary (280 vs 281, '?' separator)
        res_stutter = graph.clean_and_normalize_transcript({
            **base,
            "transcript": "[10:00] Pat (PATIENT): ache\n[10:00] Pat (PATIENT): ache in chest\n[10:00] Pat (PATIENT): any fever?\n[10:00] Pat (PATIENT): since morning",
        })
        self.assertIn("ache in chest", res_stutter["cleaned_transcript"])
        self.assertIn("any fever? since morning", res_stutter["cleaned_transcript"])

        res_merge_limit = graph.clean_and_normalize_transcript({
            **base,
            "transcript": f"[10:00] Pat (PATIENT): {'a' * 270}\n[10:00] Pat (PATIENT): {'b' * 15}",
        })
        self.assertEqual(len(res_merge_limit["cleaned_transcript"].splitlines()), 2)

        # _split_transcript_chunks exact boundary: "aaaa" (len=4 -> line_len=5) + "bbbb" (line_len=5)
        self.assertEqual(graph._split_transcript_chunks("aaaa\nbbbb", max_chars=10), ["aaaa\nbbbb"])
        self.assertEqual(graph._split_transcript_chunks("aaaa\nbbbb", max_chars=9), ["aaaa", "bbbb"])

        # _extractive_condense: punctuation-only turn skipped before real turn + scoring weights
        condensed, pts = graph._extractive_condense(
            "Pat (PATIENT): ...\n"
            "Pat (PATIENT): ok\n"
            "Doc (DOCTOR): Take 500mg fever tablet?\n"
            "Pat (PATIENT): fever"
        )
        self.assertEqual(len(pts), 3)
        self.assertIn("Doc (DOCTOR): Take 500mg fever tablet?", pts)
        self.assertIn("Pat (PATIENT): fever", condensed)

        # _parse_summary_response all 6 keys & whitespace key_points filtered
        parsed6 = graph._parse_summary_response(
            json.dumps({
                "communication_summary": " Sum ",
                "key_points": [" ", "P1"],
                "observations": " Obs ",
                "doctor_advice": " Adv ",
                "prescribed_actions": " Act ",
                "follow_up": " Fup ",
            }),
            base,
        )
        self.assertEqual(
            parsed6,
            {
                "communication_summary": "Sum",
                "key_points": ["P1"],
                "observations": "Obs",
                "doctor_advice": "Adv",
                "prescribed_actions": "Act",
                "follow_up": "Fup",
            },
        )

        # _deterministic_synthesis all precedence branches
        syn_empty = graph._deterministic_synthesis(base)
        self.assertEqual(syn_empty["observations"], "")
        self.assertEqual(syn_empty["doctor_advice"], "")
        self.assertEqual(syn_empty["follow_up"], "")

        syn_notes = graph._deterministic_synthesis({**base, "doctor_notes": "Hydrate"})
        self.assertIn("Telehealth assessment for Teleconsultation follow-up. Clinician notes: Hydrate", syn_notes["observations"])
        self.assertEqual(syn_notes["doctor_advice"], "Hydrate")
        self.assertIn("Seek immediate emergency medical care", syn_notes["follow_up"])

        syn_cleaned = graph._deterministic_synthesis({**base, "cleaned_transcript": "Pat (PATIENT): Cough."})
        self.assertEqual(syn_cleaned["doctor_advice"], "Follow clinician guidance discussed during the consultation.")

        # condense_transcript > SHORT_TRANSCRIPT_CHAR_THRESHOLD without LLM uses max_points=7, with LLM checks prompt
        med_lines = "\n".join(f"Doc (DOCTOR): Symptom point {i} with dose {i}mg?" for i in range(12))
        self.assertGreater(len(med_lines), graph.SHORT_TRANSCRIPT_CHAR_THRESHOLD)
        with patch.object(graph, "get_llm", return_value=None):
            c_no_llm = graph.condense_transcript({**base, "cleaned_transcript": med_lines})
            self.assertEqual(len(c_no_llm["key_points"]), 7)

        cond_msgs = []

        def _cap_cond(pv):
            cond_msgs.append(pv.to_messages())
            return AIMessage(content="- Point A")

        with patch.object(graph, "get_llm", return_value=RunnableLambda(_cap_cond)):
            c_llm = graph.condense_transcript({**base, "chief_complaint": "Headache", "cleaned_transcript": med_lines})
            self.assertEqual(c_llm["key_points"], ["Point A"])
            self.assertIn("3-6 concise, high-signal", cond_msgs[0][0].content)
            self.assertIn("Chief Complaint: Headache", cond_msgs[0][1].content)

        # map_reduce_condense_transcript prompt inspection + synthesize_clinical_summary prompt inspection
        long_lines = "\n".join(f"Doc (DOCTOR): Segment detail number {i} for fever and cough." for i in range(55))
        mr_msgs = []

        def _cap_mr(pv):
            mr_msgs.append(pv.to_messages())
            return AIMessage(content="- Consolidated point")

        with patch.object(graph, "get_llm", return_value=RunnableLambda(_cap_mr)):
            mr_res = graph.map_reduce_condense_transcript({**base, "patient_name": "Anu", "doctor_name": "Dr. B", "chief_complaint": "Fever", "cleaned_transcript": long_lines})
            self.assertEqual(mr_res["key_points"], ["Consolidated point"])
            self.assertTrue(any("dense clinical facts" in m[0].content for m in mr_msgs))
            self.assertTrue(any("Segment 1:" in m[1].content and "Anu" in m[1].content for m in mr_msgs))

        syn_msgs = []

        def _cap_syn(pv):
            syn_msgs.append(pv.to_messages())
            return AIMessage(content='{"communication_summary":"Summary ok.","key_points":["K1"],"observations":"Clear","doctor_advice":"Rest","prescribed_actions":"None","follow_up":"PRN"}')

        with patch.object(graph, "get_llm", return_value=RunnableLambda(_cap_syn)):
            graph.synthesize_clinical_summary({**base, "needs_ai_synthesis": True, "cleaned_transcript": "Pat (PATIENT): Cough."})
            self.assertIn("clinical documentation specialist", syn_msgs[0][0].content)
            self.assertIn("(none recorded)", syn_msgs[0][1].content)

        # verify_and_enforce_guardrails skips Key Takeaways if bullet marker already present + preserves unverified replacement
        gd_bullets = graph.verify_and_enforce_guardrails({
            **base,
            "cleaned_transcript": "Pat (PATIENT): Fever",
            "key_points": ["Fever"],
            "communication_summary": "Summary\n• Fever",
            "observations": "BP 190/110 mmHg",
            "doctor_advice": "Adv",
            "prescribed_actions": "Act",
            "follow_up": "Fup",
        })
        self.assertNotIn("Key Takeaways:", gd_bullets["communication_summary"])
        self.assertEqual(
            gd_bullets["observations"],
            "Visual and symptom assessment conducted over secure telehealth for Teleconsultation follow-up.",
        )
        self.assertEqual(gd_bullets["condensed_transcript"], "- Fever")
        self.assertEqual(
            gd_bullets["safety_disclaimer"],
            "Optimal clinical summary generated by LangChain + LangGraph pipeline and verified for clinical compliance.",
        )

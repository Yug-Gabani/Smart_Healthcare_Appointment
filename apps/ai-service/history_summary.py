"""
PulseCare AI Pre-Visit Patient History Summarizer (FR-07 / FR-15).

Generates a plain-language summary and bullet highlights of a patient's past
appointments and pre-visit triage questionnaires before an upcoming visit.
Includes a deterministic fallback when no LLM provider key is configured or
if the LLM call fails, so clinicians always receive an accurate plain-language brief.
"""

from __future__ import annotations

import json
import logging
import re
from typing import List, Optional

from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from llm_factory import extract_text, get_llm as _factory_get_llm

log = logging.getLogger("pulsecare.history_summary")

ADVISORY_DISCLAIMER = (
    "Advisory AI summary of historical records for clinician review only — never a diagnosis."
)


class PastVisitItem(BaseModel):
    date: str = ""
    doctor_name: str = ""
    specialty: str = ""
    consultation_type: str = ""
    status: str = ""
    chief_complaint: str = ""
    notes: str = ""
    summary_advice: str = ""
    prescribed_medications: List[str] = Field(default_factory=list)


class QuestionnaireItem(BaseModel):
    date: str = ""
    chief_complaint: str = ""
    symptoms: List[str] = Field(default_factory=list)
    duration_days: int = 0
    pain_level: int = 0
    fever: bool = False
    chest_pain: bool = False
    shortness_of_breath: bool = False
    urgency: str = "ROUTINE"
    rationale: str = ""


class PatientHistorySummaryRequest(BaseModel):
    patient_name: str = "Patient"
    patient_age: Optional[int] = None
    patient_gender: Optional[str] = None
    blood_group: Optional[str] = None
    allergies: Optional[str] = None
    conditions: Optional[str] = None
    current_complaint: Optional[str] = None
    past_visits: List[PastVisitItem] = Field(default_factory=list)
    questionnaires: List[QuestionnaireItem] = Field(default_factory=list)


class PatientHistorySummaryResponse(BaseModel):
    plain_language_summary: str
    key_highlights: List[str] = Field(default_factory=list)
    ai_powered: bool = False
    disclaimer: str = ADVISORY_DISCLAIMER


def fallback_summary(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if demo_bits else "Patient"

    if payload.past_visits:
        completed = [v for v in payload.past_visits if v.status.upper() == "COMPLETED"]
        latest = payload.past_visits[0]
        parts.append(
            f"{payload.patient_name} ({demo_desc}) has {len(payload.past_visits)} recorded prior visit(s) "
            f"({len(completed)} completed), most recently on {latest.date or 'an earlier date'} "
            f"with {latest.doctor_name or 'a clinician'} ({latest.specialty or 'General'}) "
            f"for {latest.chief_complaint or 'follow-up care'}."
        )
        meds = [m for v in payload.past_visits[:3] for m in v.prescribed_medications]
        if meds:
            unique_meds = list(dict.fromkeys(meds))[:5]
            parts.append(f"Previously prescribed medications include {', '.join(unique_meds)}.")
            highlights.append(f"Recent medications: {', '.join(unique_meds)}")
    else:
        parts.append(f"{payload.patient_name} ({demo_desc}) has no prior visits recorded on PulseCare.")
        highlights.append("First recorded visit on platform (no prior visit history).")

    if payload.questionnaires:
        q = payload.questionnaires[0]
        flags = []
        if q.fever:
            flags.append("fever")
        if q.chest_pain:
            flags.append("chest pain")
        if q.shortness_of_breath:
            flags.append("shortness of breath")
        flag_text = f" Flagged symptoms: {', '.join(flags)}." if flags else ""
        parts.append(
            f"Across {len(payload.questionnaires)} pre-visit questionnaire(s), the latest intake reports "
            f"'{q.chief_complaint or 'symptoms'}' lasting {q.duration_days} day(s) with pain {q.pain_level}/10 "
            f"(triage urgency: {q.urgency}).{flag_text}"
        )
        highlights.append(
            f"Latest questionnaire: {q.chief_complaint or 'N/A'} — {q.duration_days}d, pain {q.pain_level}/10 ({q.urgency})"
        )
        if flags:
            highlights.append(f"Reported warning symptoms: {', '.join(flags)}")

    if payload.allergies and payload.allergies.strip():
        parts.append(f"Known allergies: {payload.allergies.strip()}.")
        highlights.append(f"Allergies: {payload.allergies.strip()}")

    if payload.conditions and payload.conditions.strip():
        parts.append(f"Reported chronic conditions: {payload.conditions.strip()}.")
        highlights.append(f"Conditions: {payload.conditions.strip()}")

    return PatientHistorySummaryResponse(
        plain_language_summary=" ".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def summarize_patient_history(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'N/A'} | Advice: {v.summary_advice or v.notes or 'N/A'} | "
        f"Meds: {', '.join(v.prescribed_medications) if v.prescribed_medications else 'None'}"
        for v in payload.past_visits[:10]
    ) or "None"

    quest_text = "\n".join(
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(q.symptoms) or 'None'} | "
        f"Duration: {q.duration_days}d | Pain: {q.pain_level}/10 | "
        f"Fever={q.fever}, ChestPain={q.chest_pain}, SOB={q.shortness_of_breath} | Urgency={q.urgency}"
        for q in payload.questionnaires[:10]
    ) or "None"

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a clinical pre-visit briefing assistant. Summarize the patient's past visits, "
            "prescriptions, health profile (allergies/conditions), and pre-visit questionnaires in clear, "
            "plain language so the attending doctor can review the patient's background in seconds before "
            "the consultation. Never invent facts not present in the data and never state a diagnosis.\n"
            "Respond strictly as valid JSON with two keys:\n"
            "- \"plain_language_summary\": string (3-5 concise sentences in plain English)\n"
            "- \"key_highlights\": array of 2-5 short strings (key clinical takeaways, allergies, recent meds, or red flags)"
        ),
        (
            "user",
            "Patient: {patient_name} (Age: {age}, Gender: {gender}, Blood Group: {blood_group})\n"
            "Allergies: {allergies}\n"
            "Chronic Conditions: {conditions}\n"
            "Upcoming Visit Complaint: {current_complaint}\n\n"
            "Past Visits:\n{visits_text}\n\n"
            "Pre-Visit Questionnaires:\n{quest_text}"
        ),
    ])

    try:
        resp = (prompt | llm).invoke({
            "patient_name": payload.patient_name,
            "age": payload.patient_age if payload.patient_age is not None else "Unknown",
            "gender": payload.patient_gender or "Unknown",
            "blood_group": payload.blood_group or "Unknown",
            "allergies": payload.allergies or "None reported",
            "conditions": payload.conditions or "None reported",
            "current_complaint": payload.current_complaint or "Not specified",
            "visits_text": visits_text,
            "quest_text": quest_text,
        })
        raw = extract_text(resp).strip()
        match = re.search(r"\{.*\}", raw, re.DOTALL)
        if not match:
            raise ValueError("LLM response did not contain JSON")
        parsed = json.loads(match.group(0))
        summary = str(parsed.get("plain_language_summary") or "").strip()
        highlights = [str(h).strip() for h in (parsed.get("key_highlights") or []) if str(h).strip()]
        if not summary:
            raise ValueError("Empty plain_language_summary")
        return PatientHistorySummaryResponse(
            plain_language_summary=summary,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


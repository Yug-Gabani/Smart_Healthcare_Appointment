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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
mutants_x_fallback_summary__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_fallback_summary__mutmut)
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


def x_fallback_summary__mutmut_orig(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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


def x_fallback_summary__mutmut_1(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = None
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


def x_fallback_summary__mutmut_2(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = None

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


def x_fallback_summary__mutmut_3(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = None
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


def x_fallback_summary__mutmut_4(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is None:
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


def x_fallback_summary__mutmut_5(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(None)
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


def x_fallback_summary__mutmut_6(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender or payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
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


def x_fallback_summary__mutmut_7(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.lower() != "PREFER_NOT_TO_SAY":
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


def x_fallback_summary__mutmut_8(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() == "PREFER_NOT_TO_SAY":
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


def x_fallback_summary__mutmut_9(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "XXPREFER_NOT_TO_SAYXX":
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


def x_fallback_summary__mutmut_10(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "prefer_not_to_say":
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


def x_fallback_summary__mutmut_11(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(None)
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


def x_fallback_summary__mutmut_12(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace(None, " "))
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


def x_fallback_summary__mutmut_13(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", None))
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


def x_fallback_summary__mutmut_14(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace(" "))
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


def x_fallback_summary__mutmut_15(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", ))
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


def x_fallback_summary__mutmut_16(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.upper().replace("_", " "))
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


def x_fallback_summary__mutmut_17(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("XX_XX", " "))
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


def x_fallback_summary__mutmut_18(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", "XX XX"))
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


def x_fallback_summary__mutmut_19(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = None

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


def x_fallback_summary__mutmut_20(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if (demo_bits) and False else "Patient"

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


def x_fallback_summary__mutmut_21(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if (demo_bits) or True else "Patient"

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


def x_fallback_summary__mutmut_22(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(None) if demo_bits else "Patient"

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


def x_fallback_summary__mutmut_23(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = "XX XX".join(demo_bits) if demo_bits else "Patient"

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


def x_fallback_summary__mutmut_24(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if demo_bits else "XXPatientXX"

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


def x_fallback_summary__mutmut_25(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if demo_bits else "patient"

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


def x_fallback_summary__mutmut_26(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    """Deterministic plain-language clinical brief when no LLM key is set."""
    parts: List[str] = []
    highlights: List[str] = []

    demo_bits = []
    if payload.patient_age is not None:
        demo_bits.append(f"{payload.patient_age}-year-old")
    if payload.patient_gender and payload.patient_gender.upper() != "PREFER_NOT_TO_SAY":
        demo_bits.append(payload.patient_gender.lower().replace("_", " "))
    demo_desc = " ".join(demo_bits) if demo_bits else "PATIENT"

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


def x_fallback_summary__mutmut_27(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        completed = None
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


def x_fallback_summary__mutmut_28(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        completed = [v for v in payload.past_visits if v.status.lower() == "COMPLETED"]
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


def x_fallback_summary__mutmut_29(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        completed = [v for v in payload.past_visits if v.status.upper() != "COMPLETED"]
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


def x_fallback_summary__mutmut_30(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        completed = [v for v in payload.past_visits if v.status.upper() == "XXCOMPLETEDXX"]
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


def x_fallback_summary__mutmut_31(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        completed = [v for v in payload.past_visits if v.status.upper() == "completed"]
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


def x_fallback_summary__mutmut_32(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        latest = None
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


def x_fallback_summary__mutmut_33(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        latest = payload.past_visits[1]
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


def x_fallback_summary__mutmut_34(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            None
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


def x_fallback_summary__mutmut_35(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"({len(completed)} completed), most recently on {latest.date and 'an earlier date'} "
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


def x_fallback_summary__mutmut_36(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"({len(completed)} completed), most recently on {latest.date or 'XXan earlier dateXX'} "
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


def x_fallback_summary__mutmut_37(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"({len(completed)} completed), most recently on {latest.date or 'AN EARLIER DATE'} "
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


def x_fallback_summary__mutmut_38(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name and 'a clinician'} ({latest.specialty or 'General'}) "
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


def x_fallback_summary__mutmut_39(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'XXa clinicianXX'} ({latest.specialty or 'General'}) "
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


def x_fallback_summary__mutmut_40(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'A CLINICIAN'} ({latest.specialty or 'General'}) "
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


def x_fallback_summary__mutmut_41(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'a clinician'} ({latest.specialty and 'General'}) "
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


def x_fallback_summary__mutmut_42(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'a clinician'} ({latest.specialty or 'XXGeneralXX'}) "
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


def x_fallback_summary__mutmut_43(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'a clinician'} ({latest.specialty or 'general'}) "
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


def x_fallback_summary__mutmut_44(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"with {latest.doctor_name or 'a clinician'} ({latest.specialty or 'GENERAL'}) "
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


def x_fallback_summary__mutmut_45(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"for {latest.chief_complaint and 'follow-up care'}."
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


def x_fallback_summary__mutmut_46(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"for {latest.chief_complaint or 'XXfollow-up careXX'}."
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


def x_fallback_summary__mutmut_47(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"for {latest.chief_complaint or 'FOLLOW-UP CARE'}."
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


def x_fallback_summary__mutmut_48(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        meds = None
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


def x_fallback_summary__mutmut_49(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        meds = [m for v in payload.past_visits[:4] for m in v.prescribed_medications]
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


def x_fallback_summary__mutmut_50(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            unique_meds = None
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


def x_fallback_summary__mutmut_51(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            unique_meds = list(None)[:5]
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


def x_fallback_summary__mutmut_52(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            unique_meds = list(dict.fromkeys(None))[:5]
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


def x_fallback_summary__mutmut_53(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            unique_meds = list(dict.fromkeys(meds))[:6]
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


def x_fallback_summary__mutmut_54(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            parts.append(None)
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


def x_fallback_summary__mutmut_55(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            parts.append(f"Previously prescribed medications include {', '.join(None)}.")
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


def x_fallback_summary__mutmut_56(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            parts.append(f"Previously prescribed medications include {'XX, XX'.join(unique_meds)}.")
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


def x_fallback_summary__mutmut_57(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(None)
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


def x_fallback_summary__mutmut_58(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(f"Recent medications: {', '.join(None)}")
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


def x_fallback_summary__mutmut_59(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(f"Recent medications: {'XX, XX'.join(unique_meds)}")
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


def x_fallback_summary__mutmut_60(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parts.append(None)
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


def x_fallback_summary__mutmut_61(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append(None)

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


def x_fallback_summary__mutmut_62(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append("XXFirst recorded visit on platform (no prior visit history).XX")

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


def x_fallback_summary__mutmut_63(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append("first recorded visit on platform (no prior visit history).")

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


def x_fallback_summary__mutmut_64(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append("FIRST RECORDED VISIT ON PLATFORM (NO PRIOR VISIT HISTORY).")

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


def x_fallback_summary__mutmut_65(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        q = None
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


def x_fallback_summary__mutmut_66(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        q = payload.questionnaires[1]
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


def x_fallback_summary__mutmut_67(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flags = None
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


def x_fallback_summary__mutmut_68(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append(None)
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


def x_fallback_summary__mutmut_69(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("XXfeverXX")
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


def x_fallback_summary__mutmut_70(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("FEVER")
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


def x_fallback_summary__mutmut_71(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append(None)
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


def x_fallback_summary__mutmut_72(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("XXchest painXX")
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


def x_fallback_summary__mutmut_73(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("CHEST PAIN")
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


def x_fallback_summary__mutmut_74(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append(None)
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


def x_fallback_summary__mutmut_75(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("XXshortness of breathXX")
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


def x_fallback_summary__mutmut_76(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            flags.append("SHORTNESS OF BREATH")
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


def x_fallback_summary__mutmut_77(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = None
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


def x_fallback_summary__mutmut_78(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = f" Flagged symptoms: {', '.join(flags)}." if (flags) and False else ""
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


def x_fallback_summary__mutmut_79(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = f" Flagged symptoms: {', '.join(flags)}." if (flags) or True else ""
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


def x_fallback_summary__mutmut_80(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = f" Flagged symptoms: {', '.join(None)}." if flags else ""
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


def x_fallback_summary__mutmut_81(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = f" Flagged symptoms: {'XX, XX'.join(flags)}." if flags else ""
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


def x_fallback_summary__mutmut_82(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        flag_text = f" Flagged symptoms: {', '.join(flags)}." if flags else "XXXX"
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


def x_fallback_summary__mutmut_83(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            None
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


def x_fallback_summary__mutmut_84(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"'{q.chief_complaint and 'symptoms'}' lasting {q.duration_days} day(s) with pain {q.pain_level}/10 "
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


def x_fallback_summary__mutmut_85(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"'{q.chief_complaint or 'XXsymptomsXX'}' lasting {q.duration_days} day(s) with pain {q.pain_level}/10 "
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


def x_fallback_summary__mutmut_86(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"'{q.chief_complaint or 'SYMPTOMS'}' lasting {q.duration_days} day(s) with pain {q.pain_level}/10 "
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


def x_fallback_summary__mutmut_87(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            None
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


def x_fallback_summary__mutmut_88(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"Latest questionnaire: {q.chief_complaint and 'N/A'} — {q.duration_days}d, pain {q.pain_level}/10 ({q.urgency})"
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


def x_fallback_summary__mutmut_89(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"Latest questionnaire: {q.chief_complaint or 'XXN/AXX'} — {q.duration_days}d, pain {q.pain_level}/10 ({q.urgency})"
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


def x_fallback_summary__mutmut_90(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            f"Latest questionnaire: {q.chief_complaint or 'n/a'} — {q.duration_days}d, pain {q.pain_level}/10 ({q.urgency})"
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


def x_fallback_summary__mutmut_91(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(None)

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


def x_fallback_summary__mutmut_92(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(f"Reported warning symptoms: {', '.join(None)}")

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


def x_fallback_summary__mutmut_93(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            highlights.append(f"Reported warning symptoms: {'XX, XX'.join(flags)}")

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


def x_fallback_summary__mutmut_94(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    if payload.allergies or payload.allergies.strip():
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


def x_fallback_summary__mutmut_95(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parts.append(None)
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


def x_fallback_summary__mutmut_96(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append(None)

    if payload.conditions and payload.conditions.strip():
        parts.append(f"Reported chronic conditions: {payload.conditions.strip()}.")
        highlights.append(f"Conditions: {payload.conditions.strip()}")

    return PatientHistorySummaryResponse(
        plain_language_summary=" ".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_97(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    if payload.conditions or payload.conditions.strip():
        parts.append(f"Reported chronic conditions: {payload.conditions.strip()}.")
        highlights.append(f"Conditions: {payload.conditions.strip()}")

    return PatientHistorySummaryResponse(
        plain_language_summary=" ".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_98(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parts.append(None)
        highlights.append(f"Conditions: {payload.conditions.strip()}")

    return PatientHistorySummaryResponse(
        plain_language_summary=" ".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_99(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights.append(None)

    return PatientHistorySummaryResponse(
        plain_language_summary=" ".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_100(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        plain_language_summary=None,
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_101(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        key_highlights=None,
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_102(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        ai_powered=None,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_103(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        disclaimer=None,
    )


def x_fallback_summary__mutmut_104(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_105(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_106(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_107(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        )


def x_fallback_summary__mutmut_108(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        plain_language_summary=" ".join(None).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_109(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        plain_language_summary="XX XX".join(parts).strip(),
        key_highlights=highlights[:5],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_110(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        key_highlights=highlights[:6],
        ai_powered=False,
        disclaimer=ADVISORY_DISCLAIMER,
    )


def x_fallback_summary__mutmut_111(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        ai_powered=True,
        disclaimer=ADVISORY_DISCLAIMER,
    )

mutants_x_fallback_summary__mutmut['_mutmut_orig'] = x_fallback_summary__mutmut_orig # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_1'] = x_fallback_summary__mutmut_1 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_2'] = x_fallback_summary__mutmut_2 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_3'] = x_fallback_summary__mutmut_3 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_4'] = x_fallback_summary__mutmut_4 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_5'] = x_fallback_summary__mutmut_5 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_6'] = x_fallback_summary__mutmut_6 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_7'] = x_fallback_summary__mutmut_7 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_8'] = x_fallback_summary__mutmut_8 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_9'] = x_fallback_summary__mutmut_9 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_10'] = x_fallback_summary__mutmut_10 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_11'] = x_fallback_summary__mutmut_11 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_12'] = x_fallback_summary__mutmut_12 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_13'] = x_fallback_summary__mutmut_13 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_14'] = x_fallback_summary__mutmut_14 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_15'] = x_fallback_summary__mutmut_15 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_16'] = x_fallback_summary__mutmut_16 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_17'] = x_fallback_summary__mutmut_17 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_18'] = x_fallback_summary__mutmut_18 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_19'] = x_fallback_summary__mutmut_19 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_20'] = x_fallback_summary__mutmut_20 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_21'] = x_fallback_summary__mutmut_21 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_22'] = x_fallback_summary__mutmut_22 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_23'] = x_fallback_summary__mutmut_23 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_24'] = x_fallback_summary__mutmut_24 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_25'] = x_fallback_summary__mutmut_25 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_26'] = x_fallback_summary__mutmut_26 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_27'] = x_fallback_summary__mutmut_27 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_28'] = x_fallback_summary__mutmut_28 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_29'] = x_fallback_summary__mutmut_29 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_30'] = x_fallback_summary__mutmut_30 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_31'] = x_fallback_summary__mutmut_31 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_32'] = x_fallback_summary__mutmut_32 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_33'] = x_fallback_summary__mutmut_33 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_34'] = x_fallback_summary__mutmut_34 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_35'] = x_fallback_summary__mutmut_35 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_36'] = x_fallback_summary__mutmut_36 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_37'] = x_fallback_summary__mutmut_37 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_38'] = x_fallback_summary__mutmut_38 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_39'] = x_fallback_summary__mutmut_39 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_40'] = x_fallback_summary__mutmut_40 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_41'] = x_fallback_summary__mutmut_41 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_42'] = x_fallback_summary__mutmut_42 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_43'] = x_fallback_summary__mutmut_43 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_44'] = x_fallback_summary__mutmut_44 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_45'] = x_fallback_summary__mutmut_45 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_46'] = x_fallback_summary__mutmut_46 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_47'] = x_fallback_summary__mutmut_47 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_48'] = x_fallback_summary__mutmut_48 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_49'] = x_fallback_summary__mutmut_49 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_50'] = x_fallback_summary__mutmut_50 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_51'] = x_fallback_summary__mutmut_51 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_52'] = x_fallback_summary__mutmut_52 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_53'] = x_fallback_summary__mutmut_53 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_54'] = x_fallback_summary__mutmut_54 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_55'] = x_fallback_summary__mutmut_55 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_56'] = x_fallback_summary__mutmut_56 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_57'] = x_fallback_summary__mutmut_57 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_58'] = x_fallback_summary__mutmut_58 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_59'] = x_fallback_summary__mutmut_59 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_60'] = x_fallback_summary__mutmut_60 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_61'] = x_fallback_summary__mutmut_61 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_62'] = x_fallback_summary__mutmut_62 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_63'] = x_fallback_summary__mutmut_63 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_64'] = x_fallback_summary__mutmut_64 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_65'] = x_fallback_summary__mutmut_65 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_66'] = x_fallback_summary__mutmut_66 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_67'] = x_fallback_summary__mutmut_67 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_68'] = x_fallback_summary__mutmut_68 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_69'] = x_fallback_summary__mutmut_69 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_70'] = x_fallback_summary__mutmut_70 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_71'] = x_fallback_summary__mutmut_71 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_72'] = x_fallback_summary__mutmut_72 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_73'] = x_fallback_summary__mutmut_73 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_74'] = x_fallback_summary__mutmut_74 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_75'] = x_fallback_summary__mutmut_75 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_76'] = x_fallback_summary__mutmut_76 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_77'] = x_fallback_summary__mutmut_77 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_78'] = x_fallback_summary__mutmut_78 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_79'] = x_fallback_summary__mutmut_79 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_80'] = x_fallback_summary__mutmut_80 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_81'] = x_fallback_summary__mutmut_81 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_82'] = x_fallback_summary__mutmut_82 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_83'] = x_fallback_summary__mutmut_83 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_84'] = x_fallback_summary__mutmut_84 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_85'] = x_fallback_summary__mutmut_85 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_86'] = x_fallback_summary__mutmut_86 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_87'] = x_fallback_summary__mutmut_87 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_88'] = x_fallback_summary__mutmut_88 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_89'] = x_fallback_summary__mutmut_89 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_90'] = x_fallback_summary__mutmut_90 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_91'] = x_fallback_summary__mutmut_91 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_92'] = x_fallback_summary__mutmut_92 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_93'] = x_fallback_summary__mutmut_93 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_94'] = x_fallback_summary__mutmut_94 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_95'] = x_fallback_summary__mutmut_95 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_96'] = x_fallback_summary__mutmut_96 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_97'] = x_fallback_summary__mutmut_97 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_98'] = x_fallback_summary__mutmut_98 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_99'] = x_fallback_summary__mutmut_99 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_100'] = x_fallback_summary__mutmut_100 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_101'] = x_fallback_summary__mutmut_101 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_102'] = x_fallback_summary__mutmut_102 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_103'] = x_fallback_summary__mutmut_103 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_104'] = x_fallback_summary__mutmut_104 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_105'] = x_fallback_summary__mutmut_105 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_106'] = x_fallback_summary__mutmut_106 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_107'] = x_fallback_summary__mutmut_107 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_108'] = x_fallback_summary__mutmut_108 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_109'] = x_fallback_summary__mutmut_109 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_110'] = x_fallback_summary__mutmut_110 # type: ignore # mutmut generated
mutants_x_fallback_summary__mutmut['x_fallback_summary__mutmut_111'] = x_fallback_summary__mutmut_111 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_summarize_patient_history__mutmut)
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


def x_summarize_patient_history__mutmut_orig(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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


def x_summarize_patient_history__mutmut_1(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = None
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


def x_summarize_patient_history__mutmut_2(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=None,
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


def x_summarize_patient_history__mutmut_3(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=None,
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


def x_summarize_patient_history__mutmut_4(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title=None,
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


def x_summarize_patient_history__mutmut_5(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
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


def x_summarize_patient_history__mutmut_6(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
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


def x_summarize_patient_history__mutmut_7(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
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


def x_summarize_patient_history__mutmut_8(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=1.15,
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


def x_summarize_patient_history__mutmut_9(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=513,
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


def x_summarize_patient_history__mutmut_10(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="XXPulseCare Patient History SummaryXX",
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


def x_summarize_patient_history__mutmut_11(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="pulsecare patient history summary",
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


def x_summarize_patient_history__mutmut_12(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PULSECARE PATIENT HISTORY SUMMARY",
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


def x_summarize_patient_history__mutmut_13(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is not None:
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


def x_summarize_patient_history__mutmut_14(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(None)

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


def x_summarize_patient_history__mutmut_15(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = None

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


def x_summarize_patient_history__mutmut_16(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) and "None"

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


def x_summarize_patient_history__mutmut_17(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        None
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


def x_summarize_patient_history__mutmut_18(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "XX\nXX".join(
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


def x_summarize_patient_history__mutmut_19(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint and 'N/A'} | Advice: {v.summary_advice or v.notes or 'N/A'} | "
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


def x_summarize_patient_history__mutmut_20(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'XXN/AXX'} | Advice: {v.summary_advice or v.notes or 'N/A'} | "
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


def x_summarize_patient_history__mutmut_21(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'n/a'} | Advice: {v.summary_advice or v.notes or 'N/A'} | "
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


def x_summarize_patient_history__mutmut_22(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'N/A'} | Advice: {v.summary_advice or v.notes and 'N/A'} | "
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


def x_summarize_patient_history__mutmut_23(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'N/A'} | Advice: {v.summary_advice and v.notes or 'N/A'} | "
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


def x_summarize_patient_history__mutmut_24(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'N/A'} | Advice: {v.summary_advice or v.notes or 'XXN/AXX'} | "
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


def x_summarize_patient_history__mutmut_25(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
    llm = _factory_get_llm(
        temperature=0.15,
        max_tokens=512,
        title="PulseCare Patient History Summary",
    )
    if llm is None:
        return fallback_summary(payload)

    visits_text = "\n".join(
        f"- [{v.date}] {v.doctor_name} ({v.specialty}) | {v.consultation_type} | Status: {v.status} | "
        f"Complaint: {v.chief_complaint or 'N/A'} | Advice: {v.summary_advice or v.notes or 'n/a'} | "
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


def x_summarize_patient_history__mutmut_26(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(v.prescribed_medications) if (v.prescribed_medications) and False else 'None'}"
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


def x_summarize_patient_history__mutmut_27(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(v.prescribed_medications) if (v.prescribed_medications) or True else 'None'}"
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


def x_summarize_patient_history__mutmut_28(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(None) if v.prescribed_medications else 'None'}"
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


def x_summarize_patient_history__mutmut_29(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {'XX, XX'.join(v.prescribed_medications) if v.prescribed_medications else 'None'}"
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


def x_summarize_patient_history__mutmut_30(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(v.prescribed_medications) if v.prescribed_medications else 'XXNoneXX'}"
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


def x_summarize_patient_history__mutmut_31(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(v.prescribed_medications) if v.prescribed_medications else 'none'}"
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


def x_summarize_patient_history__mutmut_32(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"Meds: {', '.join(v.prescribed_medications) if v.prescribed_medications else 'NONE'}"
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


def x_summarize_patient_history__mutmut_33(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        for v in payload.past_visits[:11]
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


def x_summarize_patient_history__mutmut_34(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "XXNoneXX"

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


def x_summarize_patient_history__mutmut_35(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "none"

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


def x_summarize_patient_history__mutmut_36(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "NONE"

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


def x_summarize_patient_history__mutmut_37(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    quest_text = None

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


def x_summarize_patient_history__mutmut_38(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) and "None"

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


def x_summarize_patient_history__mutmut_39(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        None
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


def x_summarize_patient_history__mutmut_40(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    quest_text = "XX\nXX".join(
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


def x_summarize_patient_history__mutmut_41(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(q.symptoms) and 'None'} | "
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


def x_summarize_patient_history__mutmut_42(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(None) or 'None'} | "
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


def x_summarize_patient_history__mutmut_43(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {'XX, XX'.join(q.symptoms) or 'None'} | "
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


def x_summarize_patient_history__mutmut_44(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(q.symptoms) or 'XXNoneXX'} | "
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


def x_summarize_patient_history__mutmut_45(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(q.symptoms) or 'none'} | "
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


def x_summarize_patient_history__mutmut_46(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        f"- [{q.date}] Complaint: {q.chief_complaint} | Symptoms: {', '.join(q.symptoms) or 'NONE'} | "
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


def x_summarize_patient_history__mutmut_47(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        for q in payload.questionnaires[:11]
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


def x_summarize_patient_history__mutmut_48(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "XXNoneXX"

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


def x_summarize_patient_history__mutmut_49(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "none"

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


def x_summarize_patient_history__mutmut_50(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
    ) or "NONE"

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


def x_summarize_patient_history__mutmut_51(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    prompt = None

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


def x_summarize_patient_history__mutmut_52(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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

    prompt = ChatPromptTemplate.from_messages(None)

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


def x_summarize_patient_history__mutmut_53(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        resp = None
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


def x_summarize_patient_history__mutmut_54(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        resp = (prompt | llm).invoke(None)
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


def x_summarize_patient_history__mutmut_55(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        resp = (prompt & llm).invoke({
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


def x_summarize_patient_history__mutmut_56(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXpatient_nameXX": payload.patient_name,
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


def x_summarize_patient_history__mutmut_57(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "PATIENT_NAME": payload.patient_name,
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


def x_summarize_patient_history__mutmut_58(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXageXX": payload.patient_age if payload.patient_age is not None else "Unknown",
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


def x_summarize_patient_history__mutmut_59(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "AGE": payload.patient_age if payload.patient_age is not None else "Unknown",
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


def x_summarize_patient_history__mutmut_60(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if (payload.patient_age is not None) and False else "Unknown",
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


def x_summarize_patient_history__mutmut_61(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if (payload.patient_age is not None) or True else "Unknown",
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


def x_summarize_patient_history__mutmut_62(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if payload.patient_age is None else "Unknown",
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


def x_summarize_patient_history__mutmut_63(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if payload.patient_age is not None else "XXUnknownXX",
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


def x_summarize_patient_history__mutmut_64(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if payload.patient_age is not None else "unknown",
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


def x_summarize_patient_history__mutmut_65(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "age": payload.patient_age if payload.patient_age is not None else "UNKNOWN",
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


def x_summarize_patient_history__mutmut_66(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXgenderXX": payload.patient_gender or "Unknown",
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


def x_summarize_patient_history__mutmut_67(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "GENDER": payload.patient_gender or "Unknown",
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


def x_summarize_patient_history__mutmut_68(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "gender": payload.patient_gender and "Unknown",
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


def x_summarize_patient_history__mutmut_69(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "gender": payload.patient_gender or "XXUnknownXX",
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


def x_summarize_patient_history__mutmut_70(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "gender": payload.patient_gender or "unknown",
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


def x_summarize_patient_history__mutmut_71(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "gender": payload.patient_gender or "UNKNOWN",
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


def x_summarize_patient_history__mutmut_72(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXblood_groupXX": payload.blood_group or "Unknown",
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


def x_summarize_patient_history__mutmut_73(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "BLOOD_GROUP": payload.blood_group or "Unknown",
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


def x_summarize_patient_history__mutmut_74(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "blood_group": payload.blood_group and "Unknown",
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


def x_summarize_patient_history__mutmut_75(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "blood_group": payload.blood_group or "XXUnknownXX",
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


def x_summarize_patient_history__mutmut_76(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "blood_group": payload.blood_group or "unknown",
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


def x_summarize_patient_history__mutmut_77(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "blood_group": payload.blood_group or "UNKNOWN",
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


def x_summarize_patient_history__mutmut_78(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXallergiesXX": payload.allergies or "None reported",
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


def x_summarize_patient_history__mutmut_79(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "ALLERGIES": payload.allergies or "None reported",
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


def x_summarize_patient_history__mutmut_80(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "allergies": payload.allergies and "None reported",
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


def x_summarize_patient_history__mutmut_81(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "allergies": payload.allergies or "XXNone reportedXX",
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


def x_summarize_patient_history__mutmut_82(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "allergies": payload.allergies or "none reported",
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


def x_summarize_patient_history__mutmut_83(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "allergies": payload.allergies or "NONE REPORTED",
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


def x_summarize_patient_history__mutmut_84(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXconditionsXX": payload.conditions or "None reported",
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


def x_summarize_patient_history__mutmut_85(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "CONDITIONS": payload.conditions or "None reported",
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


def x_summarize_patient_history__mutmut_86(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "conditions": payload.conditions and "None reported",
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


def x_summarize_patient_history__mutmut_87(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "conditions": payload.conditions or "XXNone reportedXX",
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


def x_summarize_patient_history__mutmut_88(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "conditions": payload.conditions or "none reported",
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


def x_summarize_patient_history__mutmut_89(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "conditions": payload.conditions or "NONE REPORTED",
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


def x_summarize_patient_history__mutmut_90(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXcurrent_complaintXX": payload.current_complaint or "Not specified",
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


def x_summarize_patient_history__mutmut_91(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "CURRENT_COMPLAINT": payload.current_complaint or "Not specified",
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


def x_summarize_patient_history__mutmut_92(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "current_complaint": payload.current_complaint and "Not specified",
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


def x_summarize_patient_history__mutmut_93(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "current_complaint": payload.current_complaint or "XXNot specifiedXX",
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


def x_summarize_patient_history__mutmut_94(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "current_complaint": payload.current_complaint or "not specified",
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


def x_summarize_patient_history__mutmut_95(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "current_complaint": payload.current_complaint or "NOT SPECIFIED",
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


def x_summarize_patient_history__mutmut_96(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXvisits_textXX": visits_text,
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


def x_summarize_patient_history__mutmut_97(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "VISITS_TEXT": visits_text,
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


def x_summarize_patient_history__mutmut_98(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "XXquest_textXX": quest_text,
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


def x_summarize_patient_history__mutmut_99(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            "QUEST_TEXT": quest_text,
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


def x_summarize_patient_history__mutmut_100(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        raw = None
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


def x_summarize_patient_history__mutmut_101(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        raw = extract_text(None).strip()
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


def x_summarize_patient_history__mutmut_102(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = None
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


def x_summarize_patient_history__mutmut_103(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(None, raw, re.DOTALL)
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


def x_summarize_patient_history__mutmut_104(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(r"\{.*\}", None, re.DOTALL)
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


def x_summarize_patient_history__mutmut_105(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(r"\{.*\}", raw, None)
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


def x_summarize_patient_history__mutmut_106(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(raw, re.DOTALL)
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


def x_summarize_patient_history__mutmut_107(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(r"\{.*\}", re.DOTALL)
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


def x_summarize_patient_history__mutmut_108(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(r"\{.*\}", raw, )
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


def x_summarize_patient_history__mutmut_109(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        match = re.search(r"XX\{.*\}XX", raw, re.DOTALL)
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


def x_summarize_patient_history__mutmut_110(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        if match:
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


def x_summarize_patient_history__mutmut_111(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError(None)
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


def x_summarize_patient_history__mutmut_112(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("XXLLM response did not contain JSONXX")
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


def x_summarize_patient_history__mutmut_113(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("llm response did not contain json")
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


def x_summarize_patient_history__mutmut_114(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("LLM RESPONSE DID NOT CONTAIN JSON")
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


def x_summarize_patient_history__mutmut_115(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parsed = None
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


def x_summarize_patient_history__mutmut_116(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parsed = json.loads(None)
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


def x_summarize_patient_history__mutmut_117(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parsed = json.loads(match.group(None))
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


def x_summarize_patient_history__mutmut_118(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        parsed = json.loads(match.group(1))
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


def x_summarize_patient_history__mutmut_119(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = None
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


def x_summarize_patient_history__mutmut_120(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(None).strip()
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


def x_summarize_patient_history__mutmut_121(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(parsed.get("plain_language_summary") and "").strip()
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


def x_summarize_patient_history__mutmut_122(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(parsed.get(None) or "").strip()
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


def x_summarize_patient_history__mutmut_123(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(parsed.get("XXplain_language_summaryXX") or "").strip()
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


def x_summarize_patient_history__mutmut_124(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(parsed.get("PLAIN_LANGUAGE_SUMMARY") or "").strip()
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


def x_summarize_patient_history__mutmut_125(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        summary = str(parsed.get("plain_language_summary") or "XXXX").strip()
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


def x_summarize_patient_history__mutmut_126(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = None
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


def x_summarize_patient_history__mutmut_127(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(None).strip() for h in (parsed.get("key_highlights") or []) if str(h).strip()]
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


def x_summarize_patient_history__mutmut_128(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(h).strip() for h in (parsed.get("key_highlights") and []) if str(h).strip()]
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


def x_summarize_patient_history__mutmut_129(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(h).strip() for h in (parsed.get(None) or []) if str(h).strip()]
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


def x_summarize_patient_history__mutmut_130(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(h).strip() for h in (parsed.get("XXkey_highlightsXX") or []) if str(h).strip()]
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


def x_summarize_patient_history__mutmut_131(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(h).strip() for h in (parsed.get("KEY_HIGHLIGHTS") or []) if str(h).strip()]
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


def x_summarize_patient_history__mutmut_132(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        highlights = [str(h).strip() for h in (parsed.get("key_highlights") or []) if str(None).strip()]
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


def x_summarize_patient_history__mutmut_133(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        if summary:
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


def x_summarize_patient_history__mutmut_134(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError(None)
        return PatientHistorySummaryResponse(
            plain_language_summary=summary,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_135(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("XXEmpty plain_language_summaryXX")
        return PatientHistorySummaryResponse(
            plain_language_summary=summary,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_136(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("empty plain_language_summary")
        return PatientHistorySummaryResponse(
            plain_language_summary=summary,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_137(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            raise ValueError("EMPTY PLAIN_LANGUAGE_SUMMARY")
        return PatientHistorySummaryResponse(
            plain_language_summary=summary,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_138(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            plain_language_summary=None,
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_139(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            key_highlights=None,
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_140(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            ai_powered=None,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_141(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            disclaimer=None,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_142(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            key_highlights=highlights[:5],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_143(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_144(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_145(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_146(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            key_highlights=highlights[:6],
            ai_powered=True,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_147(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
            ai_powered=False,
            disclaimer=ADVISORY_DISCLAIMER,
        )
    except Exception as exc:
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_148(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning(None, exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_149(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", None)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_150(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning(exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_151(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning("Patient history LLM summary failed (%s); using deterministic fallback", )
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_152(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning("XXPatient history LLM summary failed (%s); using deterministic fallbackXX", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_153(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning("patient history llm summary failed (%s); using deterministic fallback", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_154(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        log.warning("PATIENT HISTORY LLM SUMMARY FAILED (%S); USING DETERMINISTIC FALLBACK", exc)
        return fallback_summary(payload)


def x_summarize_patient_history__mutmut_155(payload: PatientHistorySummaryRequest) -> PatientHistorySummaryResponse:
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
        return fallback_summary(None)

mutants_x_summarize_patient_history__mutmut['_mutmut_orig'] = x_summarize_patient_history__mutmut_orig # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_1'] = x_summarize_patient_history__mutmut_1 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_2'] = x_summarize_patient_history__mutmut_2 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_3'] = x_summarize_patient_history__mutmut_3 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_4'] = x_summarize_patient_history__mutmut_4 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_5'] = x_summarize_patient_history__mutmut_5 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_6'] = x_summarize_patient_history__mutmut_6 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_7'] = x_summarize_patient_history__mutmut_7 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_8'] = x_summarize_patient_history__mutmut_8 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_9'] = x_summarize_patient_history__mutmut_9 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_10'] = x_summarize_patient_history__mutmut_10 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_11'] = x_summarize_patient_history__mutmut_11 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_12'] = x_summarize_patient_history__mutmut_12 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_13'] = x_summarize_patient_history__mutmut_13 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_14'] = x_summarize_patient_history__mutmut_14 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_15'] = x_summarize_patient_history__mutmut_15 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_16'] = x_summarize_patient_history__mutmut_16 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_17'] = x_summarize_patient_history__mutmut_17 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_18'] = x_summarize_patient_history__mutmut_18 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_19'] = x_summarize_patient_history__mutmut_19 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_20'] = x_summarize_patient_history__mutmut_20 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_21'] = x_summarize_patient_history__mutmut_21 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_22'] = x_summarize_patient_history__mutmut_22 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_23'] = x_summarize_patient_history__mutmut_23 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_24'] = x_summarize_patient_history__mutmut_24 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_25'] = x_summarize_patient_history__mutmut_25 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_26'] = x_summarize_patient_history__mutmut_26 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_27'] = x_summarize_patient_history__mutmut_27 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_28'] = x_summarize_patient_history__mutmut_28 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_29'] = x_summarize_patient_history__mutmut_29 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_30'] = x_summarize_patient_history__mutmut_30 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_31'] = x_summarize_patient_history__mutmut_31 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_32'] = x_summarize_patient_history__mutmut_32 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_33'] = x_summarize_patient_history__mutmut_33 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_34'] = x_summarize_patient_history__mutmut_34 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_35'] = x_summarize_patient_history__mutmut_35 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_36'] = x_summarize_patient_history__mutmut_36 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_37'] = x_summarize_patient_history__mutmut_37 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_38'] = x_summarize_patient_history__mutmut_38 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_39'] = x_summarize_patient_history__mutmut_39 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_40'] = x_summarize_patient_history__mutmut_40 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_41'] = x_summarize_patient_history__mutmut_41 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_42'] = x_summarize_patient_history__mutmut_42 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_43'] = x_summarize_patient_history__mutmut_43 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_44'] = x_summarize_patient_history__mutmut_44 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_45'] = x_summarize_patient_history__mutmut_45 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_46'] = x_summarize_patient_history__mutmut_46 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_47'] = x_summarize_patient_history__mutmut_47 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_48'] = x_summarize_patient_history__mutmut_48 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_49'] = x_summarize_patient_history__mutmut_49 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_50'] = x_summarize_patient_history__mutmut_50 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_51'] = x_summarize_patient_history__mutmut_51 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_52'] = x_summarize_patient_history__mutmut_52 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_53'] = x_summarize_patient_history__mutmut_53 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_54'] = x_summarize_patient_history__mutmut_54 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_55'] = x_summarize_patient_history__mutmut_55 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_56'] = x_summarize_patient_history__mutmut_56 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_57'] = x_summarize_patient_history__mutmut_57 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_58'] = x_summarize_patient_history__mutmut_58 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_59'] = x_summarize_patient_history__mutmut_59 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_60'] = x_summarize_patient_history__mutmut_60 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_61'] = x_summarize_patient_history__mutmut_61 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_62'] = x_summarize_patient_history__mutmut_62 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_63'] = x_summarize_patient_history__mutmut_63 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_64'] = x_summarize_patient_history__mutmut_64 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_65'] = x_summarize_patient_history__mutmut_65 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_66'] = x_summarize_patient_history__mutmut_66 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_67'] = x_summarize_patient_history__mutmut_67 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_68'] = x_summarize_patient_history__mutmut_68 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_69'] = x_summarize_patient_history__mutmut_69 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_70'] = x_summarize_patient_history__mutmut_70 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_71'] = x_summarize_patient_history__mutmut_71 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_72'] = x_summarize_patient_history__mutmut_72 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_73'] = x_summarize_patient_history__mutmut_73 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_74'] = x_summarize_patient_history__mutmut_74 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_75'] = x_summarize_patient_history__mutmut_75 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_76'] = x_summarize_patient_history__mutmut_76 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_77'] = x_summarize_patient_history__mutmut_77 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_78'] = x_summarize_patient_history__mutmut_78 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_79'] = x_summarize_patient_history__mutmut_79 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_80'] = x_summarize_patient_history__mutmut_80 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_81'] = x_summarize_patient_history__mutmut_81 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_82'] = x_summarize_patient_history__mutmut_82 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_83'] = x_summarize_patient_history__mutmut_83 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_84'] = x_summarize_patient_history__mutmut_84 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_85'] = x_summarize_patient_history__mutmut_85 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_86'] = x_summarize_patient_history__mutmut_86 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_87'] = x_summarize_patient_history__mutmut_87 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_88'] = x_summarize_patient_history__mutmut_88 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_89'] = x_summarize_patient_history__mutmut_89 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_90'] = x_summarize_patient_history__mutmut_90 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_91'] = x_summarize_patient_history__mutmut_91 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_92'] = x_summarize_patient_history__mutmut_92 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_93'] = x_summarize_patient_history__mutmut_93 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_94'] = x_summarize_patient_history__mutmut_94 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_95'] = x_summarize_patient_history__mutmut_95 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_96'] = x_summarize_patient_history__mutmut_96 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_97'] = x_summarize_patient_history__mutmut_97 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_98'] = x_summarize_patient_history__mutmut_98 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_99'] = x_summarize_patient_history__mutmut_99 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_100'] = x_summarize_patient_history__mutmut_100 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_101'] = x_summarize_patient_history__mutmut_101 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_102'] = x_summarize_patient_history__mutmut_102 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_103'] = x_summarize_patient_history__mutmut_103 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_104'] = x_summarize_patient_history__mutmut_104 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_105'] = x_summarize_patient_history__mutmut_105 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_106'] = x_summarize_patient_history__mutmut_106 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_107'] = x_summarize_patient_history__mutmut_107 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_108'] = x_summarize_patient_history__mutmut_108 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_109'] = x_summarize_patient_history__mutmut_109 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_110'] = x_summarize_patient_history__mutmut_110 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_111'] = x_summarize_patient_history__mutmut_111 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_112'] = x_summarize_patient_history__mutmut_112 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_113'] = x_summarize_patient_history__mutmut_113 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_114'] = x_summarize_patient_history__mutmut_114 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_115'] = x_summarize_patient_history__mutmut_115 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_116'] = x_summarize_patient_history__mutmut_116 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_117'] = x_summarize_patient_history__mutmut_117 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_118'] = x_summarize_patient_history__mutmut_118 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_119'] = x_summarize_patient_history__mutmut_119 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_120'] = x_summarize_patient_history__mutmut_120 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_121'] = x_summarize_patient_history__mutmut_121 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_122'] = x_summarize_patient_history__mutmut_122 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_123'] = x_summarize_patient_history__mutmut_123 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_124'] = x_summarize_patient_history__mutmut_124 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_125'] = x_summarize_patient_history__mutmut_125 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_126'] = x_summarize_patient_history__mutmut_126 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_127'] = x_summarize_patient_history__mutmut_127 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_128'] = x_summarize_patient_history__mutmut_128 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_129'] = x_summarize_patient_history__mutmut_129 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_130'] = x_summarize_patient_history__mutmut_130 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_131'] = x_summarize_patient_history__mutmut_131 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_132'] = x_summarize_patient_history__mutmut_132 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_133'] = x_summarize_patient_history__mutmut_133 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_134'] = x_summarize_patient_history__mutmut_134 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_135'] = x_summarize_patient_history__mutmut_135 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_136'] = x_summarize_patient_history__mutmut_136 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_137'] = x_summarize_patient_history__mutmut_137 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_138'] = x_summarize_patient_history__mutmut_138 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_139'] = x_summarize_patient_history__mutmut_139 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_140'] = x_summarize_patient_history__mutmut_140 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_141'] = x_summarize_patient_history__mutmut_141 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_142'] = x_summarize_patient_history__mutmut_142 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_143'] = x_summarize_patient_history__mutmut_143 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_144'] = x_summarize_patient_history__mutmut_144 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_145'] = x_summarize_patient_history__mutmut_145 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_146'] = x_summarize_patient_history__mutmut_146 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_147'] = x_summarize_patient_history__mutmut_147 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_148'] = x_summarize_patient_history__mutmut_148 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_149'] = x_summarize_patient_history__mutmut_149 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_150'] = x_summarize_patient_history__mutmut_150 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_151'] = x_summarize_patient_history__mutmut_151 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_152'] = x_summarize_patient_history__mutmut_152 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_153'] = x_summarize_patient_history__mutmut_153 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_154'] = x_summarize_patient_history__mutmut_154 # type: ignore # mutmut generated
mutants_x_summarize_patient_history__mutmut['x_summarize_patient_history__mutmut_155'] = x_summarize_patient_history__mutmut_155 # type: ignore # mutmut generated


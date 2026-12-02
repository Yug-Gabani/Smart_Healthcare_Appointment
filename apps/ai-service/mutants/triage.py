"""
PulseCare AI pre-visit triage.

Takes a patient's structured intake (chief complaint, symptoms, duration, pain,
flags) and returns an advisory urgency + specialty + rationale.

Important safety principle: the backend STILL runs its deterministic red-flag
check on top of whatever this returns and can only UPGRADE urgency, never
downgrade it. This module can safely focus on being thorough + helpful; the
backend owns the never-miss-a-heart-attack guarantee.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import List, Optional

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from llm_factory import get_llm as _factory_get_llm, extract_text

log = logging.getLogger("pulsecare.triage")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


# ---------- request / response models ----------

class TriageAssessRequest(BaseModel):
    chief_complaint: str
    symptoms: List[str] = Field(default_factory=list)
    duration_days: int = Field(..., ge=0, le=180)
    pain_level: int = Field(..., ge=0, le=10)
    fever: bool = False
    chest_pain: bool = False
    shortness_of_breath: bool = False


class TriageAssessResult(BaseModel):
    urgency: str  # 'EMERGENCY' | 'URGENT' | 'ROUTINE'
    rationale: str
    suggested_specialty: str
    red_flags: List[str] = Field(default_factory=list)
    recommended_actions: List[str] = Field(default_factory=list)
    confidence: float = Field(0.75, ge=0.0, le=1.0)
    ai_powered: bool = True
mutants_x__get_llm__mutmut: MutantDict = {}  # type: ignore # mutmut generated


# ---------- LLM wiring ----------

@_mutmut_mutated(mutants_x__get_llm__mutmut)
def _get_llm():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_orig():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_1():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=None,
        max_tokens=512,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_2():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=None,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_3():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title=None,
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_4():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        max_tokens=512,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_5():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_6():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_7():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=1.1,
        max_tokens=512,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_8():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=513,
        title="PulseCare Pre-Visit Triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_9():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title="XXPulseCare Pre-Visit TriageXX",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_10():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title="pulsecare pre-visit triage",
    )


# ---------- LLM wiring ----------

def x__get_llm__mutmut_11():
    # Delegate provider selection to the shared factory. Triage is clinical,
    # not creative, so temperature stays low and 512 tokens is plenty for
    # the compact JSON we expect back.
    return _factory_get_llm(
        temperature=0.1,
        max_tokens=512,
        title="PULSECARE PRE-VISIT TRIAGE",
    )

mutants_x__get_llm__mutmut['_mutmut_orig'] = x__get_llm__mutmut_orig # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_1'] = x__get_llm__mutmut_1 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_2'] = x__get_llm__mutmut_2 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_3'] = x__get_llm__mutmut_3 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_4'] = x__get_llm__mutmut_4 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_5'] = x__get_llm__mutmut_5 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_6'] = x__get_llm__mutmut_6 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_7'] = x__get_llm__mutmut_7 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_8'] = x__get_llm__mutmut_8 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_9'] = x__get_llm__mutmut_9 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_10'] = x__get_llm__mutmut_10 # type: ignore # mutmut generated
mutants_x__get_llm__mutmut['x__get_llm__mutmut_11'] = x__get_llm__mutmut_11 # type: ignore # mutmut generated


# ---------- deterministic fallback (mirrors backend TriageService rules) ----------

_CRITICAL_KEYWORDS = (
    "chest pain", "chest tightness", "shortness of breath",
    "severe bleeding", "unconscious", "stroke", "paralysis",
    "anaphylaxis", "severe burn", "head injury",
)

_SPECIALTY_KEYWORDS = {
    "Cardiology": ("chest", "heart", "cardiac", "palpitation"),
    "Pulmonology": ("cough", "wheezing", "asthma", "breath"),
    "Dermatology": ("rash", "skin", "allergic", "itching"),
    "Neurology": ("headache", "migraine", "numbness", "seizure", "dizziness"),
    "Gastroenterology": ("stomach", "abdominal", "nausea", "vomiting", "diarrhea"),
    "Obstetrics & Gynaecology": ("pregnancy", "obstetric", "menstrual"),
    "Pediatrics": ("child", "pediatric", "infant"),
    "Orthopedics": ("joint", "fracture", "sprain", "back pain"),
}
mutants_x__deterministic_assessment__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__deterministic_assessment__mutmut)
def _deterministic_assessment(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_orig(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_1(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = None

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_2(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).upper()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_3(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join(None).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_4(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = "XX XX".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_5(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] - list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_6(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(None)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_7(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = None
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_8(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append(None)
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_9(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("XXChest pain reportedXX")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_10(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_11(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("CHEST PAIN REPORTED")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_12(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append(None)
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_13(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("XXShortness of breath reportedXX")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_14(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_15(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("SHORTNESS OF BREATH REPORTED")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_16(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level > 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_17(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 9:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_18(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(None)
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_19(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob or kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_20(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw not in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_21(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_22(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).upper():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_23(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(None).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_24(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in "XX XX".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_25(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(None)

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_26(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = None
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_27(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "XXEMERGENCYXX"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_28(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "emergency"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_29(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = None
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_30(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "XXCritical red-flag indicators detected. Emergency department care XX"
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_31(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "critical red-flag indicators detected. emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_32(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "CRITICAL RED-FLAG INDICATORS DETECTED. EMERGENCY DEPARTMENT CARE "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_33(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = None
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_34(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "XXGo to the nearest emergency department or call an ambulance now.XX",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_35(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_36(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "GO TO THE NEAREST EMERGENCY DEPARTMENT OR CALL AN AMBULANCE NOW.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_37(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "XXDo not drive yourself if symptoms are severe.XX",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_38(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_39(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "DO NOT DRIVE YOURSELF IF SYMPTOMS ARE SEVERE.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_40(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 and req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_41(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever and req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_42(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level > 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_43(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 6 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_44(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days > 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_45(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 4:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_46(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = None
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_47(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "XXURGENTXX"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_48(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "urgent"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_49(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = None
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_50(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "XXElevated symptom burden with ongoing systemic indicators. A same-day XX"
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_51(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "elevated symptom burden with ongoing systemic indicators. a same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_52(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "ELEVATED SYMPTOM BURDEN WITH ONGOING SYSTEMIC INDICATORS. A SAME-DAY "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_53(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = None
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_54(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "XXBook a same-day appointment with a doctor.XX",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_55(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_56(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "BOOK A SAME-DAY APPOINTMENT WITH A DOCTOR.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_57(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "XXMonitor for new red-flag symptoms (chest pain, breathing difficulty).XX",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_58(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_59(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "MONITOR FOR NEW RED-FLAG SYMPTOMS (CHEST PAIN, BREATHING DIFFICULTY).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_60(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = None
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_61(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "XXROUTINEXX"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_62(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "routine"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_63(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = None
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_64(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "XXStable clinical parameters. A standard scheduled clinic or video XX"
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_65(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "stable clinical parameters. a standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_66(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "STABLE CLINICAL PARAMETERS. A STANDARD SCHEDULED CLINIC OR VIDEO "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_67(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = None

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_68(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "XXBook a routine appointment at your convenience within the next few days.XX",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_69(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_70(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "BOOK A ROUTINE APPOINTMENT AT YOUR CONVENIENCE WITHIN THE NEXT FEW DAYS.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_71(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "XXRest, hydrate, and monitor symptoms.XX",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_72(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_73(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "REST, HYDRATE, AND MONITOR SYMPTOMS.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_74(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = None
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_75(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "XXGeneral MedicineXX"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_76(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "general medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_77(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "GENERAL MEDICINE"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_78(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(None):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_79(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw not in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_80(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = None
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_81(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            return
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_82(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" or specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_83(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency != "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_84(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "XXEMERGENCYXX" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_85(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "emergency" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_86(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty != "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_87(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "XXGeneral MedicineXX":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_88(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "general medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_89(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "GENERAL MEDICINE":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_90(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = None

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_91(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "XXEmergency & Internal MedicineXX"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_92(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "emergency & internal medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_93(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "EMERGENCY & INTERNAL MEDICINE"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_94(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=None,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_95(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=None,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_96(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=None,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_97(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=None,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_98(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=None,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_99(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=None,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_100(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=None,
    )


def x__deterministic_assessment__mutmut_101(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_102(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_103(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_104(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_105(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        confidence=0.70,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_106(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_107(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        )


def x__deterministic_assessment__mutmut_108(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=1.7,
        ai_powered=False,
    )


def x__deterministic_assessment__mutmut_109(req: TriageAssessRequest) -> TriageAssessResult:
    """Fallback when the LLM is unavailable. Also serves as the safety baseline."""
    symptoms_blob = " ".join([req.chief_complaint] + list(req.symptoms)).lower()

    red_flags: List[str] = []
    if req.chest_pain:
        red_flags.append("Chest pain reported")
    if req.shortness_of_breath:
        red_flags.append("Shortness of breath reported")
    if req.pain_level >= 8:
        red_flags.append(f"Severe pain ({req.pain_level}/10)")
    for kw in _CRITICAL_KEYWORDS:
        if kw in symptoms_blob and kw not in " ".join(red_flags).lower():
            red_flags.append(f"Keyword: {kw}")

    if red_flags:
        urgency = "EMERGENCY"
        rationale = (
            "Critical red-flag indicators detected. Emergency department care "
            "strongly advised; do not wait for a scheduled appointment."
        )
        actions = [
            "Go to the nearest emergency department or call an ambulance now.",
            "Do not drive yourself if symptoms are severe.",
        ]
    elif req.fever or req.pain_level >= 5 or req.duration_days >= 3:
        urgency = "URGENT"
        rationale = (
            "Elevated symptom burden with ongoing systemic indicators. A same-day "
            "clinical assessment is recommended."
        )
        actions = [
            "Book a same-day appointment with a doctor.",
            "Monitor for new red-flag symptoms (chest pain, breathing difficulty).",
        ]
    else:
        urgency = "ROUTINE"
        rationale = (
            "Stable clinical parameters. A standard scheduled clinic or video "
            "telehealth consultation is appropriate."
        )
        actions = [
            "Book a routine appointment at your convenience within the next few days.",
            "Rest, hydrate, and monitor symptoms.",
        ]

    specialty = "General Medicine"
    for spec, keywords in _SPECIALTY_KEYWORDS.items():
        if any(kw in symptoms_blob for kw in keywords):
            specialty = spec
            break
    if urgency == "EMERGENCY" and specialty == "General Medicine":
        specialty = "Emergency & Internal Medicine"

    return TriageAssessResult(
        urgency=urgency,
        rationale=rationale,
        suggested_specialty=specialty,
        red_flags=red_flags,
        recommended_actions=actions,
        confidence=0.70,
        ai_powered=True,
    )

mutants_x__deterministic_assessment__mutmut['_mutmut_orig'] = x__deterministic_assessment__mutmut_orig # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_1'] = x__deterministic_assessment__mutmut_1 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_2'] = x__deterministic_assessment__mutmut_2 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_3'] = x__deterministic_assessment__mutmut_3 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_4'] = x__deterministic_assessment__mutmut_4 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_5'] = x__deterministic_assessment__mutmut_5 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_6'] = x__deterministic_assessment__mutmut_6 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_7'] = x__deterministic_assessment__mutmut_7 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_8'] = x__deterministic_assessment__mutmut_8 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_9'] = x__deterministic_assessment__mutmut_9 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_10'] = x__deterministic_assessment__mutmut_10 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_11'] = x__deterministic_assessment__mutmut_11 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_12'] = x__deterministic_assessment__mutmut_12 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_13'] = x__deterministic_assessment__mutmut_13 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_14'] = x__deterministic_assessment__mutmut_14 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_15'] = x__deterministic_assessment__mutmut_15 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_16'] = x__deterministic_assessment__mutmut_16 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_17'] = x__deterministic_assessment__mutmut_17 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_18'] = x__deterministic_assessment__mutmut_18 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_19'] = x__deterministic_assessment__mutmut_19 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_20'] = x__deterministic_assessment__mutmut_20 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_21'] = x__deterministic_assessment__mutmut_21 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_22'] = x__deterministic_assessment__mutmut_22 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_23'] = x__deterministic_assessment__mutmut_23 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_24'] = x__deterministic_assessment__mutmut_24 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_25'] = x__deterministic_assessment__mutmut_25 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_26'] = x__deterministic_assessment__mutmut_26 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_27'] = x__deterministic_assessment__mutmut_27 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_28'] = x__deterministic_assessment__mutmut_28 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_29'] = x__deterministic_assessment__mutmut_29 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_30'] = x__deterministic_assessment__mutmut_30 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_31'] = x__deterministic_assessment__mutmut_31 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_32'] = x__deterministic_assessment__mutmut_32 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_33'] = x__deterministic_assessment__mutmut_33 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_34'] = x__deterministic_assessment__mutmut_34 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_35'] = x__deterministic_assessment__mutmut_35 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_36'] = x__deterministic_assessment__mutmut_36 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_37'] = x__deterministic_assessment__mutmut_37 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_38'] = x__deterministic_assessment__mutmut_38 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_39'] = x__deterministic_assessment__mutmut_39 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_40'] = x__deterministic_assessment__mutmut_40 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_41'] = x__deterministic_assessment__mutmut_41 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_42'] = x__deterministic_assessment__mutmut_42 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_43'] = x__deterministic_assessment__mutmut_43 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_44'] = x__deterministic_assessment__mutmut_44 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_45'] = x__deterministic_assessment__mutmut_45 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_46'] = x__deterministic_assessment__mutmut_46 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_47'] = x__deterministic_assessment__mutmut_47 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_48'] = x__deterministic_assessment__mutmut_48 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_49'] = x__deterministic_assessment__mutmut_49 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_50'] = x__deterministic_assessment__mutmut_50 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_51'] = x__deterministic_assessment__mutmut_51 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_52'] = x__deterministic_assessment__mutmut_52 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_53'] = x__deterministic_assessment__mutmut_53 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_54'] = x__deterministic_assessment__mutmut_54 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_55'] = x__deterministic_assessment__mutmut_55 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_56'] = x__deterministic_assessment__mutmut_56 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_57'] = x__deterministic_assessment__mutmut_57 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_58'] = x__deterministic_assessment__mutmut_58 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_59'] = x__deterministic_assessment__mutmut_59 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_60'] = x__deterministic_assessment__mutmut_60 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_61'] = x__deterministic_assessment__mutmut_61 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_62'] = x__deterministic_assessment__mutmut_62 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_63'] = x__deterministic_assessment__mutmut_63 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_64'] = x__deterministic_assessment__mutmut_64 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_65'] = x__deterministic_assessment__mutmut_65 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_66'] = x__deterministic_assessment__mutmut_66 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_67'] = x__deterministic_assessment__mutmut_67 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_68'] = x__deterministic_assessment__mutmut_68 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_69'] = x__deterministic_assessment__mutmut_69 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_70'] = x__deterministic_assessment__mutmut_70 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_71'] = x__deterministic_assessment__mutmut_71 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_72'] = x__deterministic_assessment__mutmut_72 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_73'] = x__deterministic_assessment__mutmut_73 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_74'] = x__deterministic_assessment__mutmut_74 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_75'] = x__deterministic_assessment__mutmut_75 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_76'] = x__deterministic_assessment__mutmut_76 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_77'] = x__deterministic_assessment__mutmut_77 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_78'] = x__deterministic_assessment__mutmut_78 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_79'] = x__deterministic_assessment__mutmut_79 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_80'] = x__deterministic_assessment__mutmut_80 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_81'] = x__deterministic_assessment__mutmut_81 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_82'] = x__deterministic_assessment__mutmut_82 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_83'] = x__deterministic_assessment__mutmut_83 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_84'] = x__deterministic_assessment__mutmut_84 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_85'] = x__deterministic_assessment__mutmut_85 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_86'] = x__deterministic_assessment__mutmut_86 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_87'] = x__deterministic_assessment__mutmut_87 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_88'] = x__deterministic_assessment__mutmut_88 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_89'] = x__deterministic_assessment__mutmut_89 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_90'] = x__deterministic_assessment__mutmut_90 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_91'] = x__deterministic_assessment__mutmut_91 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_92'] = x__deterministic_assessment__mutmut_92 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_93'] = x__deterministic_assessment__mutmut_93 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_94'] = x__deterministic_assessment__mutmut_94 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_95'] = x__deterministic_assessment__mutmut_95 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_96'] = x__deterministic_assessment__mutmut_96 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_97'] = x__deterministic_assessment__mutmut_97 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_98'] = x__deterministic_assessment__mutmut_98 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_99'] = x__deterministic_assessment__mutmut_99 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_100'] = x__deterministic_assessment__mutmut_100 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_101'] = x__deterministic_assessment__mutmut_101 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_102'] = x__deterministic_assessment__mutmut_102 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_103'] = x__deterministic_assessment__mutmut_103 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_104'] = x__deterministic_assessment__mutmut_104 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_105'] = x__deterministic_assessment__mutmut_105 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_106'] = x__deterministic_assessment__mutmut_106 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_107'] = x__deterministic_assessment__mutmut_107 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_108'] = x__deterministic_assessment__mutmut_108 # type: ignore # mutmut generated
mutants_x__deterministic_assessment__mutmut['x__deterministic_assessment__mutmut_109'] = x__deterministic_assessment__mutmut_109 # type: ignore # mutmut generated


# ---------- prompt + parsing ----------

_SYSTEM_PROMPT = """You are a clinical triage assistant for a patient-facing booking app.
You review a patient's self-reported pre-visit intake and produce ADVISORY
guidance for the booking flow. You are not making a diagnosis.

Output a single JSON object with EXACTLY these keys and nothing else. No prose
outside the JSON. No markdown code fences. No comments.

{{
  "urgency": "EMERGENCY" | "URGENT" | "ROUTINE",
  "rationale": "2-3 sentences, plain language, suitable for the patient to read",
  "suggested_specialty": "e.g. Cardiology, Pulmonology, Dermatology, Neurology, Gastroenterology, Orthopedics, General Medicine, Pediatrics, Obstetrics & Gynaecology, Emergency & Internal Medicine",
  "red_flags": ["short bullet"],
  "recommended_actions": ["short bullet"],
  "confidence": 0.0 to 1.0
}}

Classification rules you MUST follow:
- EMERGENCY: chest pain, respiratory distress, severe pain (>=8/10), neurological
  deficits, severe bleeding, loss of consciousness, anaphylaxis, stroke signs,
  pregnancy complications.
- URGENT: moderate-to-severe pain (5-7/10), fever, symptoms lasting >=3 days,
  worsening symptoms, infection signs.
- ROUTINE: mild symptoms, short duration, no red flags, stable parameters.

For recommended_actions, give 2-4 concrete steps the patient should take right
now (go to ER, book same-day, monitor specific signs, etc). Keep each item
under 20 words.

Never invent symptoms the patient did not report. Never give medication advice.
Never diagnose. If unsure, bias toward the higher urgency category.
"""

_JSON_FENCE_RE = re.compile(r"^```(?:json)?\s*(.*?)\s*```$", re.DOTALL)
mutants_x__strip_fence__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__strip_fence__mutmut)
def _strip_fence(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(1).strip() if match else raw


def x__strip_fence__mutmut_orig(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(1).strip() if match else raw


def x__strip_fence__mutmut_1(raw: str) -> str:
    raw = None
    match = _JSON_FENCE_RE.match(raw)
    return match.group(1).strip() if match else raw


def x__strip_fence__mutmut_2(raw: str) -> str:
    raw = raw.strip()
    match = None
    return match.group(1).strip() if match else raw


def x__strip_fence__mutmut_3(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(None)
    return match.group(1).strip() if match else raw


def x__strip_fence__mutmut_4(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(1).strip() if (match) and False else raw


def x__strip_fence__mutmut_5(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(1).strip() if (match) or True else raw


def x__strip_fence__mutmut_6(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(None).strip() if match else raw


def x__strip_fence__mutmut_7(raw: str) -> str:
    raw = raw.strip()
    match = _JSON_FENCE_RE.match(raw)
    return match.group(2).strip() if match else raw

mutants_x__strip_fence__mutmut['_mutmut_orig'] = x__strip_fence__mutmut_orig # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_1'] = x__strip_fence__mutmut_1 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_2'] = x__strip_fence__mutmut_2 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_3'] = x__strip_fence__mutmut_3 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_4'] = x__strip_fence__mutmut_4 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_5'] = x__strip_fence__mutmut_5 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_6'] = x__strip_fence__mutmut_6 # type: ignore # mutmut generated
mutants_x__strip_fence__mutmut['x__strip_fence__mutmut_7'] = x__strip_fence__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_llm_output__mutmut)
def _parse_llm_output(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_orig(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_1(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = None
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_2(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(None)
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_3(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(None))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_4(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = None
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_5(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).lower()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_6(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(None).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_7(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get(None, "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_8(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", None)).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_9(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_10(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", )).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_11(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("XXurgencyXX", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_12(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("URGENCY", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_13(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "XXXX")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_14(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_15(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("XXEMERGENCYXX", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_16(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("emergency", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_17(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "XXURGENTXX", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_18(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "urgent", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_19(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "XXROUTINEXX"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_20(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "routine"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_21(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = None

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_22(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = None
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_23(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) and []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_24(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(None) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_25(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_26(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(None).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_27(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(None).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_28(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:7]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_29(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = None
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_30(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(None)
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_31(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get(None, fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_32(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", None))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_33(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get(fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_34(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", ))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_35(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("XXconfidenceXX", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_36(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("CONFIDENCE", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_37(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = None
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_38(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = None

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_39(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(None, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_40(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, None)

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_41(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_42(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, )

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_43(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(1.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_44(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(None, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_45(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, None))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_46(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_47(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, ))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_48(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(2.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_49(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=None,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_50(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=None,
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_51(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=None,
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_52(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=None,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_53(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=None,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_54(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=None,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_55(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=None,
    )


def x__parse_llm_output__mutmut_56(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_57(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_58(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_59(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_60(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_61(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_62(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        )


def x__parse_llm_output__mutmut_63(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(None).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_64(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") and fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_65(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get(None) or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_66(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("XXrationaleXX") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_67(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("RATIONALE") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_68(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(None).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_69(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") and fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_70(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get(None) or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_71(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("XXsuggested_specialtyXX") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_72(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("SUGGESTED_SPECIALTY") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_73(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") and fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_74(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list(None) or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_75(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("XXred_flagsXX") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_76(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("RED_FLAGS") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_77(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") and fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_78(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list(None) or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_79(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("XXrecommended_actionsXX") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_80(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("RECOMMENDED_ACTIONS") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=True,
    )


def x__parse_llm_output__mutmut_81(raw: str, fallback: TriageAssessResult) -> TriageAssessResult:
    """Parse the model's JSON. On any failure, degrade to the deterministic fallback."""
    try:
        data = json.loads(_strip_fence(raw))
    except (json.JSONDecodeError, ValueError):
        return fallback

    urgency = str(data.get("urgency", "")).upper()
    if urgency not in ("EMERGENCY", "URGENT", "ROUTINE"):
        urgency = fallback.urgency

    def _str_list(key: str) -> List[str]:
        v = data.get(key) or []
        if not isinstance(v, list):
            return []
        return [str(x).strip() for x in v if str(x).strip()][:6]

    try:
        confidence = float(data.get("confidence", fallback.confidence))
    except (TypeError, ValueError):
        confidence = fallback.confidence
    confidence = max(0.0, min(1.0, confidence))

    return TriageAssessResult(
        urgency=urgency,
        rationale=str(data.get("rationale") or fallback.rationale).strip(),
        suggested_specialty=str(data.get("suggested_specialty") or fallback.suggested_specialty).strip(),
        red_flags=_str_list("red_flags") or fallback.red_flags,
        recommended_actions=_str_list("recommended_actions") or fallback.recommended_actions,
        confidence=confidence,
        ai_powered=False,
    )

mutants_x__parse_llm_output__mutmut['_mutmut_orig'] = x__parse_llm_output__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_1'] = x__parse_llm_output__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_2'] = x__parse_llm_output__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_3'] = x__parse_llm_output__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_4'] = x__parse_llm_output__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_5'] = x__parse_llm_output__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_6'] = x__parse_llm_output__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_7'] = x__parse_llm_output__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_8'] = x__parse_llm_output__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_9'] = x__parse_llm_output__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_10'] = x__parse_llm_output__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_11'] = x__parse_llm_output__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_12'] = x__parse_llm_output__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_13'] = x__parse_llm_output__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_14'] = x__parse_llm_output__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_15'] = x__parse_llm_output__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_16'] = x__parse_llm_output__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_17'] = x__parse_llm_output__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_18'] = x__parse_llm_output__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_19'] = x__parse_llm_output__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_20'] = x__parse_llm_output__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_21'] = x__parse_llm_output__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_22'] = x__parse_llm_output__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_23'] = x__parse_llm_output__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_24'] = x__parse_llm_output__mutmut_24 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_25'] = x__parse_llm_output__mutmut_25 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_26'] = x__parse_llm_output__mutmut_26 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_27'] = x__parse_llm_output__mutmut_27 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_28'] = x__parse_llm_output__mutmut_28 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_29'] = x__parse_llm_output__mutmut_29 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_30'] = x__parse_llm_output__mutmut_30 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_31'] = x__parse_llm_output__mutmut_31 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_32'] = x__parse_llm_output__mutmut_32 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_33'] = x__parse_llm_output__mutmut_33 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_34'] = x__parse_llm_output__mutmut_34 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_35'] = x__parse_llm_output__mutmut_35 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_36'] = x__parse_llm_output__mutmut_36 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_37'] = x__parse_llm_output__mutmut_37 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_38'] = x__parse_llm_output__mutmut_38 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_39'] = x__parse_llm_output__mutmut_39 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_40'] = x__parse_llm_output__mutmut_40 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_41'] = x__parse_llm_output__mutmut_41 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_42'] = x__parse_llm_output__mutmut_42 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_43'] = x__parse_llm_output__mutmut_43 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_44'] = x__parse_llm_output__mutmut_44 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_45'] = x__parse_llm_output__mutmut_45 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_46'] = x__parse_llm_output__mutmut_46 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_47'] = x__parse_llm_output__mutmut_47 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_48'] = x__parse_llm_output__mutmut_48 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_49'] = x__parse_llm_output__mutmut_49 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_50'] = x__parse_llm_output__mutmut_50 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_51'] = x__parse_llm_output__mutmut_51 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_52'] = x__parse_llm_output__mutmut_52 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_53'] = x__parse_llm_output__mutmut_53 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_54'] = x__parse_llm_output__mutmut_54 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_55'] = x__parse_llm_output__mutmut_55 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_56'] = x__parse_llm_output__mutmut_56 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_57'] = x__parse_llm_output__mutmut_57 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_58'] = x__parse_llm_output__mutmut_58 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_59'] = x__parse_llm_output__mutmut_59 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_60'] = x__parse_llm_output__mutmut_60 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_61'] = x__parse_llm_output__mutmut_61 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_62'] = x__parse_llm_output__mutmut_62 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_63'] = x__parse_llm_output__mutmut_63 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_64'] = x__parse_llm_output__mutmut_64 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_65'] = x__parse_llm_output__mutmut_65 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_66'] = x__parse_llm_output__mutmut_66 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_67'] = x__parse_llm_output__mutmut_67 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_68'] = x__parse_llm_output__mutmut_68 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_69'] = x__parse_llm_output__mutmut_69 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_70'] = x__parse_llm_output__mutmut_70 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_71'] = x__parse_llm_output__mutmut_71 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_72'] = x__parse_llm_output__mutmut_72 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_73'] = x__parse_llm_output__mutmut_73 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_74'] = x__parse_llm_output__mutmut_74 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_75'] = x__parse_llm_output__mutmut_75 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_76'] = x__parse_llm_output__mutmut_76 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_77'] = x__parse_llm_output__mutmut_77 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_78'] = x__parse_llm_output__mutmut_78 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_79'] = x__parse_llm_output__mutmut_79 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_80'] = x__parse_llm_output__mutmut_80 # type: ignore # mutmut generated
mutants_x__parse_llm_output__mutmut['x__parse_llm_output__mutmut_81'] = x__parse_llm_output__mutmut_81 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut: MutantDict = {}  # type: ignore # mutmut generated


# ---------- public entry point ----------

@_mutmut_mutated(mutants_x_assess_triage__mutmut)
def assess_triage(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_orig(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_1(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = None
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_2(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(None)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_3(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = None
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_4(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is not None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_5(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = None
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_6(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages(None)
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_7(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("XXsystemXX", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_8(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("SYSTEM", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_9(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("XXuserXX",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_10(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("USER",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_11(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = None
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_12(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt & llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_13(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = None
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_14(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke(None)
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_15(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "XXchief_complaintXX": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_16(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "CHIEF_COMPLAINT": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_17(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "XXsymptomsXX": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_18(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "SYMPTOMS": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_19(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if (req.symptoms) and False else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_20(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if (req.symptoms) or True else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_21(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(None) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_22(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": "XX, XX".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_23(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "XX(none listed)XX",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_24(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(NONE LISTED)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_25(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "XXduration_daysXX": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_26(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "DURATION_DAYS": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_27(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "XXpain_levelXX": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_28(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "PAIN_LEVEL": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_29(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "XXfeverXX": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_30(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "FEVER": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_31(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if (req.fever) and False else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_32(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if (req.fever) or True else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_33(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "XXyesXX" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_34(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "YES" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_35(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "XXnoXX",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_36(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "NO",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_37(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "XXchest_painXX": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_38(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "CHEST_PAIN": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_39(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if (req.chest_pain) and False else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_40(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if (req.chest_pain) or True else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_41(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "XXyesXX" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_42(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "YES" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_43(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "XXnoXX",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_44(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "NO",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_45(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "XXshortness_of_breathXX": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_46(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "SHORTNESS_OF_BREATH": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_47(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if (req.shortness_of_breath) and False else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_48(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if (req.shortness_of_breath) or True else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_49(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "XXyesXX" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_50(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "YES" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_51(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "XXnoXX",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_52(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "NO",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_53(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = None
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_54(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(None)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_55(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_56(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning(None)
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_57(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("XXLLM returned empty content, using deterministic fallbackXX")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_58(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("llm returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_59(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM RETURNED EMPTY CONTENT, USING DETERMINISTIC FALLBACK")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_60(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = None
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_61(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(None, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_62(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, None)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_63(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_64(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, )
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_65(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_66(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning(None, content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_67(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", None)
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_68(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning(content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_69(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", )
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_70(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("XXLLM output could not be parsed as JSON, using deterministic fallback. XX"
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_71(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("llm output could not be parsed as json, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_72(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM OUTPUT COULD NOT BE PARSED AS JSON, USING DETERMINISTIC FALLBACK. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_73(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "XXFirst 200 chars of raw output: %rXX", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_74(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "first 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_75(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "FIRST 200 CHARS OF RAW OUTPUT: %R", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_76(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:201])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_77(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception(None,
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_78(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      None, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_79(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, None)
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_80(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception(type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_81(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_82(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, )
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_83(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("XXAI triage call failed (%s: %s) — using deterministic fallbackXX",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_84(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("ai triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_85(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI TRIAGE CALL FAILED (%S: %S) — USING DETERMINISTIC FALLBACK",
                      type(exc).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_86(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(None).__name__, str(exc)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_87(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(None)[:300])
        return deterministic


# ---------- public entry point ----------

def x_assess_triage__mutmut_88(req: TriageAssessRequest) -> TriageAssessResult:
    """Call Claude for advisory triage. Fall back to deterministic rules on any failure."""
    deterministic = _deterministic_assessment(req)
    llm = _get_llm()
    if llm is None:
        return deterministic

    prompt = ChatPromptTemplate.from_messages([
        ("system", _SYSTEM_PROMPT),
        ("user",
         "Chief complaint: {chief_complaint}\n"
         "Symptoms reported: {symptoms}\n"
         "Duration (days): {duration_days}\n"
         "Pain level (0-10): {pain_level}\n"
         "Fever: {fever}\n"
         "Chest pain reported: {chest_pain}\n"
         "Shortness of breath reported: {shortness_of_breath}\n\n"
         "Return the JSON object described in the system message."),
    ])
    try:
        chain = prompt | llm
        resp = chain.invoke({
            "chief_complaint": req.chief_complaint,
            "symptoms": ", ".join(req.symptoms) if req.symptoms else "(none listed)",
            "duration_days": req.duration_days,
            "pain_level": req.pain_level,
            "fever": "yes" if req.fever else "no",
            "chest_pain": "yes" if req.chest_pain else "no",
            "shortness_of_breath": "yes" if req.shortness_of_breath else "no",
        })
        content = extract_text(resp)
        if not content.strip():
            log.warning("LLM returned empty content, using deterministic fallback")
            return deterministic
        parsed = _parse_llm_output(content, deterministic)
        if not parsed.ai_powered:
            log.warning("LLM output could not be parsed as JSON, using deterministic fallback. "
                        "First 200 chars of raw output: %r", content[:200])
        return parsed
    except Exception as exc:
        # Log the real reason (API key wrong, model unavailable, quota, network)
        # so the operator can diagnose. Still return the deterministic fallback
        # so the patient-facing flow never breaks.
        log.exception("AI triage call failed (%s: %s) — using deterministic fallback",
                      type(exc).__name__, str(exc)[:301])
        return deterministic

mutants_x_assess_triage__mutmut['_mutmut_orig'] = x_assess_triage__mutmut_orig # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_1'] = x_assess_triage__mutmut_1 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_2'] = x_assess_triage__mutmut_2 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_3'] = x_assess_triage__mutmut_3 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_4'] = x_assess_triage__mutmut_4 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_5'] = x_assess_triage__mutmut_5 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_6'] = x_assess_triage__mutmut_6 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_7'] = x_assess_triage__mutmut_7 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_8'] = x_assess_triage__mutmut_8 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_9'] = x_assess_triage__mutmut_9 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_10'] = x_assess_triage__mutmut_10 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_11'] = x_assess_triage__mutmut_11 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_12'] = x_assess_triage__mutmut_12 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_13'] = x_assess_triage__mutmut_13 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_14'] = x_assess_triage__mutmut_14 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_15'] = x_assess_triage__mutmut_15 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_16'] = x_assess_triage__mutmut_16 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_17'] = x_assess_triage__mutmut_17 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_18'] = x_assess_triage__mutmut_18 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_19'] = x_assess_triage__mutmut_19 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_20'] = x_assess_triage__mutmut_20 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_21'] = x_assess_triage__mutmut_21 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_22'] = x_assess_triage__mutmut_22 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_23'] = x_assess_triage__mutmut_23 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_24'] = x_assess_triage__mutmut_24 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_25'] = x_assess_triage__mutmut_25 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_26'] = x_assess_triage__mutmut_26 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_27'] = x_assess_triage__mutmut_27 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_28'] = x_assess_triage__mutmut_28 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_29'] = x_assess_triage__mutmut_29 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_30'] = x_assess_triage__mutmut_30 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_31'] = x_assess_triage__mutmut_31 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_32'] = x_assess_triage__mutmut_32 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_33'] = x_assess_triage__mutmut_33 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_34'] = x_assess_triage__mutmut_34 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_35'] = x_assess_triage__mutmut_35 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_36'] = x_assess_triage__mutmut_36 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_37'] = x_assess_triage__mutmut_37 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_38'] = x_assess_triage__mutmut_38 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_39'] = x_assess_triage__mutmut_39 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_40'] = x_assess_triage__mutmut_40 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_41'] = x_assess_triage__mutmut_41 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_42'] = x_assess_triage__mutmut_42 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_43'] = x_assess_triage__mutmut_43 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_44'] = x_assess_triage__mutmut_44 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_45'] = x_assess_triage__mutmut_45 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_46'] = x_assess_triage__mutmut_46 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_47'] = x_assess_triage__mutmut_47 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_48'] = x_assess_triage__mutmut_48 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_49'] = x_assess_triage__mutmut_49 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_50'] = x_assess_triage__mutmut_50 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_51'] = x_assess_triage__mutmut_51 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_52'] = x_assess_triage__mutmut_52 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_53'] = x_assess_triage__mutmut_53 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_54'] = x_assess_triage__mutmut_54 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_55'] = x_assess_triage__mutmut_55 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_56'] = x_assess_triage__mutmut_56 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_57'] = x_assess_triage__mutmut_57 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_58'] = x_assess_triage__mutmut_58 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_59'] = x_assess_triage__mutmut_59 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_60'] = x_assess_triage__mutmut_60 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_61'] = x_assess_triage__mutmut_61 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_62'] = x_assess_triage__mutmut_62 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_63'] = x_assess_triage__mutmut_63 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_64'] = x_assess_triage__mutmut_64 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_65'] = x_assess_triage__mutmut_65 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_66'] = x_assess_triage__mutmut_66 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_67'] = x_assess_triage__mutmut_67 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_68'] = x_assess_triage__mutmut_68 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_69'] = x_assess_triage__mutmut_69 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_70'] = x_assess_triage__mutmut_70 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_71'] = x_assess_triage__mutmut_71 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_72'] = x_assess_triage__mutmut_72 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_73'] = x_assess_triage__mutmut_73 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_74'] = x_assess_triage__mutmut_74 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_75'] = x_assess_triage__mutmut_75 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_76'] = x_assess_triage__mutmut_76 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_77'] = x_assess_triage__mutmut_77 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_78'] = x_assess_triage__mutmut_78 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_79'] = x_assess_triage__mutmut_79 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_80'] = x_assess_triage__mutmut_80 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_81'] = x_assess_triage__mutmut_81 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_82'] = x_assess_triage__mutmut_82 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_83'] = x_assess_triage__mutmut_83 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_84'] = x_assess_triage__mutmut_84 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_85'] = x_assess_triage__mutmut_85 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_86'] = x_assess_triage__mutmut_86 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_87'] = x_assess_triage__mutmut_87 # type: ignore # mutmut generated
mutants_x_assess_triage__mutmut['x_assess_triage__mutmut_88'] = x_assess_triage__mutmut_88 # type: ignore # mutmut generated

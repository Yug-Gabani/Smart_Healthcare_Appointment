import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
from graph import consultation_graph, ConsultationState
from queue_advisor import QueuePatientItem, QueueAdvisorResult, analyze_doctor_queue
from triage import TriageAssessRequest, TriageAssessResult, assess_triage
from history_summary import (
    PatientHistorySummaryRequest,
    PatientHistorySummaryResponse,
    summarize_patient_history,
)
from llm_factory import active_provider, active_model
from chatbot import router as chatbot_router

app = FastAPI(
    title="PulseCare AI Service",
    description="LangChain + LangGraph Telehealth Meeting Summarizer powered by OpenRouter",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chatbot_router)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class ConsultationSummaryRequest(BaseModel):
    patient_name: Optional[str] = Field("Patient", description="Name of the patient")
    doctor_name: Optional[str] = Field("Doctor", description="Name of the clinician")
    chief_complaint: Optional[str] = Field("", description="Primary symptom or reason for visit")
    transcript: Optional[str] = Field("", description="Full conversation transcript or in-call chat logs")
    doctor_notes: Optional[str] = Field("", description="Clinician advice and notes taken during call")
    observations: Optional[str] = Field("", description="Clinician recorded vitals and objective exam findings")
    prescribed_actions: Optional[str] = Field("", description="Clinician prescribed actions, medications, or tests")
    follow_up: Optional[str] = Field("", description="Clinician follow-up plan and instructions")


class ConsultationSummaryResponse(BaseModel):
    chief_complaint: str
    communication_summary: Optional[str] = Field("", description="Full holistic summary of the video call communication")
    condensed_transcript: str = Field("", description="Cleaned and condensed dialogue digest")
    key_points: List[str] = Field(default_factory=list, description="Concise clinical takeaways from the transcript")
    observations: str
    doctor_advice: str
    prescribed_actions: str
    follow_up: str
    safety_disclaimer: str


@app.get("/health")
def health_check():
    provider = active_provider()
    return {
        "status": "healthy",
        "service": "ai-service",
        "engine": "LangGraph + LangChain",
        "provider": provider,                       # 'google' | 'openrouter' | 'none'
        "ai_configured": provider != "none",
        "model": active_model() or "(none configured; deterministic fallback)",
    }


@app.post("/summarize-consultation", response_model=ConsultationSummaryResponse)
def summarize_consultation(payload: ConsultationSummaryRequest):
    try:
        initial_state: ConsultationState = {
            "patient_name": payload.patient_name or "Patient",
            "doctor_name": payload.doctor_name or "Doctor",
            "chief_complaint": payload.chief_complaint or "Telehealth consultation",
            "transcript": payload.transcript or "",
            "doctor_notes": payload.doctor_notes or "",
            "clinician_observations": payload.observations or "",
            "clinician_prescribed_actions": payload.prescribed_actions or "",
            "clinician_follow_up": payload.follow_up or "",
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
        }

        # Execute the LangGraph pipeline
        final_state = consultation_graph.invoke(initial_state)

        return ConsultationSummaryResponse(
            chief_complaint=payload.chief_complaint or "Teleconsultation follow-up",
            communication_summary=final_state.get("communication_summary") or "",
            condensed_transcript=final_state.get("condensed_transcript") or "",
            key_points=final_state.get("key_points") or [],
            observations=final_state.get("observations") or "",
            doctor_advice=final_state.get("doctor_advice") or "",
            prescribed_actions=final_state.get("prescribed_actions") or "",
            follow_up=final_state.get("follow_up") or "",
            safety_disclaimer=final_state.get("safety_disclaimer") or "PulseCare Telehealth AI Meeting Summary",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LangGraph summarization error: {str(e)}")


class QueueAdvisorRequest(BaseModel):
    doctor_name: Optional[str] = Field("Doctor", description="Attending clinician name")
    queue: List[QueuePatientItem] = Field(default_factory=list, description="Current appointment queue")


@app.post("/queue-advisor", response_model=QueueAdvisorResult)
def queue_advisor(payload: QueueAdvisorRequest):
    """
    LangChain Clinical Triage Advisor for Doctor Queue.
    Evaluates emergency severity, red-flag symptoms, and recommends optimal priority ordering.
    """
    try:
        return analyze_doctor_queue(payload.queue, doctor_name=payload.doctor_name or "Doctor")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Queue Advisor error: {str(e)}")


@app.post("/triage-assess", response_model=TriageAssessResult)
def triage_assess(payload: TriageAssessRequest):
    """
    Pre-visit AI triage. Takes the patient's structured intake and returns an
    advisory urgency + suggested specialty + plain-language rationale + red
    flags + recommended next actions.

    The backend wraps this with a deterministic safety floor that can only
    UPGRADE urgency (never downgrade), so even if the LLM misclassifies a
    chest-pain case as routine, the patient will still be routed to emergency.
    """
    try:
        return assess_triage(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI triage error: {str(e)}")


@app.post("/summarize-patient-history", response_model=PatientHistorySummaryResponse)
def summarize_patient_history_endpoint(payload: PatientHistorySummaryRequest):
    """
    Pre-visit patient history & questionnaire summarizer (FR-07 / FR-15).
    Returns a plain-language brief for the attending doctor before the visit.
    """
    try:
        return summarize_patient_history(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Patient history summary error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8001"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)


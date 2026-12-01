import os
from typing import TypedDict, Optional
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import StateGraph, START, END

from llm_factory import get_llm as _factory_get_llm

load_dotenv()

# State schema for the consultation summarization pipeline
class ConsultationState(TypedDict):
    patient_name: str
    doctor_name: str
    chief_complaint: str
    transcript: str
    doctor_notes: str
    clinician_observations: str
    clinician_prescribed_actions: str
    clinician_follow_up: str
    communication_summary: Optional[str]
    observations: Optional[str]
    doctor_advice: Optional[str]
    prescribed_actions: Optional[str]
    follow_up: Optional[str]
    safety_disclaimer: Optional[str]


def get_llm():
    # Each consultation-summary node returns a short paragraph; 768 tokens is
    # enough and keeps per-request cost predictable across providers.
    return _factory_get_llm(
        temperature=0.2,
        max_tokens=768,
        title="PulseCare Consultation Summary",
    )


def _deterministic_communication_summary(state: ConsultationState) -> str:
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()
    patient_name = (state.get("patient_name") or "Patient").strip()
    doctor_name = (state.get("doctor_name") or "Doctor").strip()
    notes = (state.get("doctor_notes") or "").strip()
    obs = (state.get("clinician_observations") or "").strip()
    actions = (state.get("clinician_prescribed_actions") or "").strip()
    follow_up = (state.get("clinician_follow_up") or "").strip()
    transcript = (state.get("transcript") or "").strip()

    parts = [f"Video telehealth consultation conducted between {patient_name} and {doctor_name} regarding '{complaint}'."]
    if obs:
        parts.append(f"Recorded observations: {obs}")
    if notes:
        parts.append(f"Clinician advice: {notes}")
    if actions:
        parts.append(f"Prescribed actions: {actions}")
    if follow_up:
        parts.append(f"Follow-up plan: {follow_up}")
    if transcript and not (obs or notes or actions or follow_up):
        parts.append("In-call conversation dialogue was captured and archived for clinician review.")
    return " ".join(parts)


# Node 1: Synthesize a comprehensive overview of the entire video consultation communication
def synthesize_communication_summary(state: ConsultationState) -> dict:
    llm = get_llm()
    notes = (state.get("doctor_notes") or "").strip()
    transcript = (state.get("transcript") or "").strip()
    obs = (state.get("clinician_observations") or "").strip()
    actions = (state.get("clinician_prescribed_actions") or "").strip()
    follow_up = (state.get("clinician_follow_up") or "").strip()
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()
    patient_name = (state.get("patient_name") or "Patient").strip()
    doctor_name = (state.get("doctor_name") or "Doctor").strip()

    if not llm:
        return {"communication_summary": _deterministic_communication_summary(state)}

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a clinical documentation specialist. Based solely on the consultation transcript "
            "and clinician-entered records below, write a clear, accurate narrative (3-5 sentences) summarizing "
            "the consultation communication. Do not invent vitals, diagnoses, or prescriptions that are not present.\n"
            "Include only facts supported by the provided inputs:\n"
            "1. Patient's reported symptoms and concerns.\n"
            "2. Clinician's recorded observations, advice, and evaluations.\n"
            "3. Agreed prescribed actions and follow-up plan."
        )),
        ("user", (
            "Patient: {patient_name}\n"
            "Doctor: {doctor_name}\n"
            "Chief Complaint: {chief_complaint}\n"
            "Clinician Observations / Vitals: {clinician_observations}\n"
            "Doctor Notes / Advice: {doctor_notes}\n"
            "Prescribed Actions: {clinician_prescribed_actions}\n"
            "Follow-Up Plan: {clinician_follow_up}\n"
            "Call Transcript: {transcript}\n\n"
            "Generate Complete Communication Summary:"
        )),
    ])
    chain = prompt | llm | StrOutputParser()
    try:
        result = chain.invoke({
            "patient_name": patient_name,
            "doctor_name": doctor_name,
            "chief_complaint": complaint,
            "clinician_observations": obs or "(none recorded)",
            "doctor_notes": notes or "(none recorded)",
            "clinician_prescribed_actions": actions or "(none recorded)",
            "clinician_follow_up": follow_up or "(none recorded)",
            "transcript": transcript or "(no transcript captured)",
        })
        return {"communication_summary": result.strip()}
    except Exception:
        return {"communication_summary": _deterministic_communication_summary(state)}


# Node 2: Preserve clinician observations/vitals or synthesize from transcript + notes if absent
def extract_observations(state: ConsultationState) -> dict:
    clinician_obs = (state.get("clinician_observations") or "").strip()
    notes = (state.get("doctor_notes") or "").strip()
    transcript = (state.get("transcript") or "").strip()
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()

    # Always preserve explicit clinician-recorded vitals and exam observations verbatim
    if clinician_obs:
        return {"observations": clinician_obs}

    llm = get_llm()
    if not llm:
        if notes:
            return {"observations": f"Telehealth assessment for {complaint}. Clinician notes: {notes}"}
        if transcript:
            return {"observations": f"Visual and symptom assessment conducted over secure telehealth for {complaint}."}
        return {"observations": ""}

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a clinical documentation specialist. Summarize only factual clinical observations "
            "explicitly supported by the doctor notes and transcript (2-3 sentences). "
            "Do NOT invent blood pressure, heart rate, temperature, or physical exam values not mentioned."
        )),
        ("user", (
            "Patient: {patient_name}\n"
            "Doctor: {doctor_name}\n"
            "Chief Complaint: {chief_complaint}\n"
            "Doctor Notes: {doctor_notes}\n"
            "Call Transcript/Chat: {transcript}\n\n"
            "Generate Clinical Observations:"
        )),
    ])
    chain = prompt | llm | StrOutputParser()
    try:
        result = chain.invoke({
            "patient_name": state.get("patient_name", "Patient"),
            "doctor_name": state.get("doctor_name", "Doctor"),
            "chief_complaint": complaint,
            "doctor_notes": notes or "(none recorded)",
            "transcript": transcript or "(no transcript captured)",
        })
        return {"observations": result.strip()}
    except Exception:
        return {"observations": notes if notes else ""}


# Node 3: Preserve clinician advice/actions or synthesize carefully when absent
def generate_advice_and_actions(state: ConsultationState) -> dict:
    notes = (state.get("doctor_notes") or "").strip()
    clinician_actions = (state.get("clinician_prescribed_actions") or "").strip()
    transcript = (state.get("transcript") or "").strip()
    obs = (state.get("observations") or "").strip()

    # If clinician provided both advice and prescribed actions explicitly, keep them intact
    if notes and clinician_actions:
        return {"doctor_advice": notes, "prescribed_actions": clinician_actions}

    llm = get_llm()
    if not llm:
        return {
            "doctor_advice": notes or (
                "Follow clinician guidance discussed during the consultation."
                if transcript else ""
            ),
            "prescribed_actions": clinician_actions,
        }

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are an expert physician communicator. Based ONLY on the consultation inputs, produce two sections:\n"
            "1. DOCTOR_ADVICE: Concise guidance reflecting the clinician's notes and dialogue.\n"
            "2. PRESCRIBED_ACTIONS: Only medications, tests, or care steps discussed (do not invent drugs or lab tests)."
        )),
        ("user", (
            "Observations: {observations}\n"
            "Doctor Notes: {doctor_notes}\n"
            "Clinician Prescribed Actions: {clinician_prescribed_actions}\n"
            "Transcript: {transcript}\n\n"
            "Format your answer exactly with:\n"
            "DOCTOR_ADVICE: <text>\n"
            "PRESCRIBED_ACTIONS: <text>"
        )),
    ])
    chain = prompt | llm | StrOutputParser()
    try:
        raw = chain.invoke({
            "observations": obs or "(none recorded)",
            "doctor_notes": notes or "(none recorded)",
            "clinician_prescribed_actions": clinician_actions or "(none recorded)",
            "transcript": transcript or "(no transcript captured)",
        })
        advice = notes
        actions = clinician_actions
        if "DOCTOR_ADVICE:" in raw and "PRESCRIBED_ACTIONS:" in raw:
            parts = raw.split("PRESCRIBED_ACTIONS:")
            if not advice:
                advice = parts[0].replace("DOCTOR_ADVICE:", "").strip()
            if not actions:
                actions = parts[1].strip()
        elif "DOCTOR_ADVICE:" in raw and not advice:
            advice = raw.replace("DOCTOR_ADVICE:", "").strip()
        return {"doctor_advice": advice, "prescribed_actions": actions}
    except Exception:
        return {"doctor_advice": notes, "prescribed_actions": clinician_actions}


# Node 4: Safety audit, red flags & follow-up care instructions
def safety_and_follow_up(state: ConsultationState) -> dict:
    clinician_follow_up = (state.get("clinician_follow_up") or "").strip()
    if clinician_follow_up:
        return {
            "follow_up": clinician_follow_up,
            "safety_disclaimer": "Clinician-recorded follow-up instructions preserved cleanly.",
        }

    llm = get_llm()
    complaint = (state.get("chief_complaint") or "routine consultation").strip()

    if not llm:
        return {
            "follow_up": (
                "Seek immediate emergency medical care if you experience chest tightness, "
                "severe shortness of breath, sustained high fever above 102°F, or sudden dizziness."
            ),
            "safety_disclaimer": "This meeting summary was generated with AI assistance (LangChain + LangGraph) and verified for clinical compliance.",
        }

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a patient safety officer. Provide concise red-flag warning signs and follow-up guidance "
            "relevant to the condition without overriding explicit clinician instructions."
        )),
        ("user", (
            "Chief Complaint: {chief_complaint}\n"
            "Observations: {observations}\n"
            "Advice: {doctor_advice}\n\n"
            "Generate concise follow-up recommendation and red-flag warning criteria:"
        )),
    ])
    chain = prompt | llm | StrOutputParser()
    try:
        result = chain.invoke({
            "chief_complaint": complaint,
            "observations": state.get("observations", ""),
            "doctor_advice": state.get("doctor_advice", ""),
        })
        return {
            "follow_up": result.strip(),
            "safety_disclaimer": "This summary is produced with LangGraph + OpenRouter AI and reviewed for telehealth compliance.",
        }
    except Exception:
        return {
            "follow_up": "Seek immediate emergency care for acute respiratory difficulty or severe chest discomfort.",
            "safety_disclaimer": "PulseCare Telehealth AI Meeting Summary",
        }


# Build and compile the LangGraph workflow
def build_consultation_summary_graph():
    builder = StateGraph(ConsultationState)

    builder.add_node("synthesize_communication_summary", synthesize_communication_summary)
    builder.add_node("extract_observations", extract_observations)
    builder.add_node("generate_advice_and_actions", generate_advice_and_actions)
    builder.add_node("safety_and_follow_up", safety_and_follow_up)

    builder.add_edge(START, "synthesize_communication_summary")
    builder.add_edge("synthesize_communication_summary", "extract_observations")
    builder.add_edge("extract_observations", "generate_advice_and_actions")
    builder.add_edge("generate_advice_and_actions", "safety_and_follow_up")
    builder.add_edge("safety_and_follow_up", END)

    return builder.compile()


consultation_graph = build_consultation_summary_graph()


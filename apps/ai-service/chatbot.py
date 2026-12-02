"""
Lightweight Agentic Chatbot Router for PulseCare ai-service.

Exposes /chatbot/message, /chatbot/stream (SSE), /chatbot/feedback, and
/chatbot/sessions/{session_id}. Queries live PulseCare backend APIs
(doctors, hospitals, pharmacy medicines, and user appointments when
authenticated) so answers reflect real database state with zero hallucination.
"""

from __future__ import annotations

import asyncio
import json
import os
import re
import time
import uuid
from collections import Counter, OrderedDict
from typing import AsyncGenerator, Dict, List, Literal, Optional

import httpx
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from llm_factory import extract_text, get_llm

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8080").rstrip("/")

# Bounded in-memory session store (safe for Render 512 MB free tier)
_MAX_SESSIONS = 500
_MAX_HISTORY_PER_SESSION = 20
_sessions: "OrderedDict[str, List[dict]]" = OrderedDict()
_feedback_log: List[dict] = []
_message_seq = 1

_EMERGENCY_PATTERNS = re.compile(
    r"\b("
    r"chest pain|heart attack|can't breathe|cannot breathe|difficulty breathing|"
    r"shortness of breath|severe bleeding|unconscious|passed out|seizure|"
    r"stroke|face drooping|slurred speech|suicidal|kill myself|overdose|anaphylaxis"
    r")\b",
    re.IGNORECASE,
)

# Grounded PulseCare knowledge snippets for platform workflows
_KNOWLEDGE_BASE = [
    {
        "title": "PulseCare Appointment Booking & Payment",
        "section": "Booking & Slots",
        "keywords": {"book", "appointment", "slot", "schedule", "visit", "pay", "payment", "razorpay", "fee"},
        "snippet": (
            "Patients can browse verified doctors by specialty, use AI Symptom Triage to find the right "
            "specialist, pick an available slot, and confirm the booking via Razorpay payment."
        ),
    },
    {
        "title": "PulseCare Cancellation & Refund Policy",
        "section": "Refund Tiers",
        "keywords": {"cancel", "refund", "reschedule", "money", "back", "hours", "policy"},
        "snippet": (
            "Cancelled appointments are automatically refunded according to notice window tiers, and the "
            "released slot becomes available for rebooking immediately."
        ),
    },
    {
        "title": "Video Consultations & Digital Prescriptions",
        "section": "Telehealth & Rx",
        "keywords": {"video", "call", "consultation", "prescription", "rx", "pdf", "download", "summary"},
        "snippet": (
            "Patients join WebRTC video consultations directly from My Appointments during the consultation "
            "window. Afterward, doctors issue signed digital prescriptions downloadable as PDF."
        ),
    },
    {
        "title": "Medical Records Vault",
        "section": "Records & Uploads",
        "keywords": {"record", "records", "vault", "upload", "report", "lab", "pdf", "document", "history"},
        "snippet": (
            "Patients can upload, categorize, preview, and share lab reports and medical documents in the "
            "Medical Records Vault so clinicians can review them before consultations."
        ),
    },
    {
        "title": "PulseCare Pharmacy & Medicine Orders",
        "section": "Pharmacy Store",
        "keywords": {"pharmacy", "medicine", "medicines", "order", "cart", "invoice", "delivery", "store"},
        "snippet": (
            "Browse medicines in the Pharmacy tab, add items to your cart, complete checkout, track order "
            "status, and download GST tax invoices as PDF."
        ),
    },
    {
        "title": "Account, Login & Registration",
        "section": "Authentication",
        "keywords": {"login", "sign", "signup", "register", "password", "account"},
        "snippet": (
            "Patients can register from the Create Account tab. Doctors submit registration details for "
            "admin verification before appearing in patient search."
        ),
    },
]


class ChatInput(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    session_id: Optional[str] = None


class Citation(BaseModel):
    title: str
    section: str
    source_url: Optional[str] = None
    last_updated: Optional[str] = None
    snippet: Optional[str] = None


class ChatOutput(BaseModel):
    session_id: str
    message_id: int
    content: str
    info_badge: Literal["verified", "general"] = "general"
    citations: List[Citation] = Field(default_factory=list)
    route: str = "general"
    latency_ms: int = 0
    is_emergency: bool = False
    suggested_actions: List[str] = Field(default_factory=list)


class FeedbackInput(BaseModel):
    message_id: int
    rating: Literal["thumbs_up", "thumbs_down"]
    comment: Optional[str] = None


def _next_message_id() -> int:
    global _message_seq
    _message_seq += 1
    return _message_seq


def _get_or_create_session(session_id: Optional[str]) -> tuple[str, List[dict]]:
    sid = (session_id or "").strip() or str(uuid.uuid4())
    if sid in _sessions:
        _sessions.move_to_end(sid)
    else:
        if len(_sessions) >= _MAX_SESSIONS:
            _sessions.popitem(last=False)
        _sessions[sid] = []
    return sid, _sessions[sid]


def _retrieve_citations(query: str) -> List[Citation]:
    tokens = set(re.findall(r"[a-z0-9]+", query.lower()))
    scored = []
    for entry in _KNOWLEDGE_BASE:
        overlap = len(tokens & entry["keywords"])
        if overlap > 0:
            scored.append((overlap, entry))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [
        Citation(
            title=entry["title"],
            section=entry["section"],
            snippet=entry["snippet"],
        )
        for _, entry in scored[:2]
    ]


def _fetch_backend_json(path: str, auth_header: Optional[str] = None) -> Optional[dict | list]:
    url = f"{BACKEND_URL}{path}"
    headers = {}
    if auth_header:
        headers["Authorization"] = auth_header
    try:
        with httpx.Client(timeout=4.0) as client:
            res = client.get(url, headers=headers)
            if res.status_code != 200:
                return None
            payload = res.json()
            if isinstance(payload, dict) and "data" in payload:
                return payload["data"]
            return payload
    except Exception:
        return None


def _extract_specialty_hint(query: str) -> Optional[str]:
    q = query.lower()
    mapping = {
        "cardio": "Cardiology",
        "heart": "Cardiology",
        "derma": "Dermatology",
        "skin": "Dermatology",
        "neuro": "Neurology",
        "ortho": "Orthopedics",
        "bone": "Orthopedics",
        "pediat": "Pediatrics",
        "child": "Pediatrics",
        "psych": "Psychiatry",
        "mental": "Psychiatry",
        "ent": "ENT",
        "ear": "ENT",
        "gynec": "Gynecology",
        "ophthalm": "Ophthalmology",
        "eye": "Ophthalmology",
        "general": "General Medicine",
    }
    for stem, spec in mapping.items():
        if stem in q:
            return spec
    return None


def _build_live_db_context(query: str, auth_header: Optional[str]) -> tuple[str, List[Citation]]:
    """
    Query real PulseCare backend endpoints relevant to the user's question.
    Returns (formatted_context_for_llm, live_citations).
    """
    q = query.lower()
    sections: List[str] = []
    live_citations: List[Citation] = []

    wants_doctors = any(
        w in q
        for w in (
            "doctor", "doctors", "specialist", "cardiolog", "dermatolog", "neurolog",
            "orthoped", "pediatric", "psychiatr", "ent", "gynec", "ophthalm",
            "general medicine", "how many", "registered", "available", "fee", "slot", "find",
        )
    )
    if wants_doctors:
        doctors = _fetch_backend_json("/api/v1/doctors", auth_header=auth_header)
        if isinstance(doctors, list):
            spec_hint = _extract_specialty_hint(q)
            by_spec = Counter((d.get("specialty") or "Unknown") for d in doctors)
            spec_summary = ", ".join(f"{spec}: {cnt}" for spec, cnt in sorted(by_spec.items()))
            if spec_hint:
                matched = [
                    d for d in doctors
                    if spec_hint.lower() in (d.get("specialty") or "").lower()
                ]
            else:
                matched = doctors

            lines = [
                f"Total approved doctors in PulseCare database: {len(doctors)}.",
                f"Breakdown by specialty: {spec_summary or 'None'}.",
            ]
            if spec_hint:
                lines.append(f"Doctors matching '{spec_hint}': {len(matched)}.")
            for d in matched[:8]:
                fee = d.get("consultationFee")
                fee_str = f"₹{fee}" if fee is not None else "N/A"
                lines.append(
                    f"- {d.get('fullName')} | Specialty: {d.get('specialty')} | "
                    f"Hospital: {d.get('hospital') or 'N/A'} | Fee: {fee_str} | "
                    f"Rating: {d.get('rating', 'N/A')} | Open slots: {d.get('openSlotCount', 0)}"
                )
            sections.append("LIVE DOCTORS DATABASE:\n" + "\n".join(lines))
            live_citations.append(
                Citation(
                    title="PulseCare Live Doctor Directory",
                    section=spec_hint or "All Specialties",
                    snippet=f"{len(matched)} matching approved doctor(s) currently registered in PulseCare.",
                )
            )
        else:
            sections.append(
                "LIVE DOCTORS DATABASE: Temporarily unavailable. Do NOT guess or invent doctor counts or names; "
                "tell the user to check the Find Doctors page directly."
            )

    wants_hospitals = any(w in q for w in ("hospital", "hospitals", "clinic", "clinics", "city", "location"))
    if wants_hospitals:
        hospitals = _fetch_backend_json("/api/v1/hospitals/public/search?size=8")
        items = hospitals.get("content", []) if isinstance(hospitals, dict) else (hospitals if isinstance(hospitals, list) else [])
        if items:
            h_lines = [
                f"- {h.get('name')} ({h.get('city', '')}, {h.get('state', '')})"
                for h in items[:8]
            ]
            sections.append("LIVE HOSPITALS DATABASE:\n" + "\n".join(h_lines))
            live_citations.append(
                Citation(
                    title="PulseCare Partner Hospitals",
                    section="Hospital Directory",
                    snippet=f"Showing {len(h_lines)} registered partner hospital(s).",
                )
            )

    wants_pharmacy = any(w in q for w in ("medicine", "medicines", "pharmacy", "tablet", "drug", "price", "stock"))
    if wants_pharmacy:
        meds = _fetch_backend_json("/api/v1/pharmacy/medicines?size=10")
        items = meds.get("content", []) if isinstance(meds, dict) else (meds if isinstance(meds, list) else [])
        if items:
            m_lines = [
                f"- {m.get('name')} | Price: ₹{m.get('price', 'N/A')} | Stock: {m.get('stockQuantity', 'N/A')}"
                for m in items[:8]
            ]
            sections.append("LIVE PHARMACY CATALOG:\n" + "\n".join(m_lines))
            live_citations.append(
                Citation(
                    title="PulseCare Pharmacy Catalog",
                    section="Live Inventory",
                    snippet=f"Showing {len(m_lines)} medicine(s) from the live pharmacy catalog.",
                )
            )

    wants_my_appts = auth_header and any(
        w in q for w in ("my appointment", "my appointments", "upcoming", "my booking", "my visit")
    )
    if wants_my_appts:
        appts = _fetch_backend_json("/api/v1/appointments", auth_header=auth_header)
        if isinstance(appts, list):
            a_lines = [
                f"- {a.get('doctorName', 'Doctor')} ({a.get('doctorSpecialty', '')}) | "
                f"Status: {a.get('status')} | Slot: {a.get('slotAt')}"
                for a in appts[:5]
            ]
            sections.append(
                f"YOUR LIVE APPOINTMENTS ({len(appts)} total):\n"
                + ("\n".join(a_lines) if a_lines else "No appointments booked yet.")
            )
            live_citations.append(
                Citation(
                    title="Your Appointments",
                    section="Live Account Data",
                    snippet=f"You currently have {len(appts)} appointment(s) on record.",
                )
            )

    return "\n\n".join(sections), live_citations


def _suggest_actions(query: str, is_emergency: bool) -> List[str]:
    if is_emergency:
        return ["Call emergency services (112 / 911)", "Go to nearest ER"]
    q = query.lower()
    actions: List[str] = []
    if any(w in q for w in ("book", "doctor", "appointment", "symptom", "pain", "fever", "cardio")):
        actions.append("Book a Visit")
    if any(w in q for w in ("prescription", "medicine", "pharmacy")):
        actions.append("Open Pharmacy")
    if any(w in q for w in ("record", "report", "lab")):
        actions.append("Open Medical Records")
    if not actions:
        actions = ["Find Doctors", "Book a Visit"]
    return actions[:3]


def _generate_reply(
    message: str,
    history: List[dict],
    auth_header: Optional[str] = None,
) -> tuple[str, List[Citation], str, bool, List[str]]:
    is_emergency = bool(_EMERGENCY_PATTERNS.search(message))
    suggested_actions = _suggest_actions(message, is_emergency)

    if is_emergency:
        content = (
            "Your message mentions symptoms that may require immediate emergency care. "
            "Please call your local emergency number (such as 112 or 911) or go to the nearest "
            "emergency room right away. Do not wait for an online appointment."
        )
        return content, [], "emergency", True, suggested_actions

    live_context, live_citations = _build_live_db_context(message, auth_header)
    kb_citations = _retrieve_citations(message)
    citations = (live_citations + kb_citations)[:3]

    route = "live_db" if live_citations else ("pulsecare_kb" if kb_citations else "general")
    llm = get_llm(temperature=0.1, max_tokens=500, title="PulseCare Chatbot")

    if llm is not None:
        kb_context = "\n".join(f"- {c.title} ({c.section}): {c.snippet}" for c in kb_citations)
        system_prompt = (
            "You are PulseCare Assistant, an accurate healthcare appointment assistant for PulseCare.\n"
            "STRICT RULES:\n"
            "1. Answer concisely, directly, and optimally for the exact question asked (under 140 words).\n"
            "2. For any question about PulseCare doctors, specialty counts, fees, open slots, hospitals, "
            "pharmacy medicines, or user appointments, rely ONLY on the LIVE DATABASE DATA below. "
            "NEVER invent numbers (such as '1,200 doctors') or ask for a US zip code.\n"
            "3. If LIVE DATABASE DATA shows 0 matching doctors or items, state that clearly.\n"
            "4. Never diagnose or prescribe medication; advise consulting a doctor for medical decisions."
        )
        if live_context:
            system_prompt += f"\n\n{live_context}"
        if kb_context:
            system_prompt += f"\n\nVERIFIED PULSECARE WORKFLOWS:\n{kb_context}"

        messages = [SystemMessage(content=system_prompt)]
        for turn in history[-6:]:
            if turn["role"] == "user":
                messages.append(HumanMessage(content=turn["content"]))
            else:
                messages.append(AIMessage(content=turn["content"]))
        messages.append(HumanMessage(content=message))

        try:
            resp = llm.invoke(messages)
            text = extract_text(resp).strip()
            if text:
                return text, citations, route, False, suggested_actions
        except Exception:
            pass

    if live_context:
        content = live_context.replace("LIVE DOCTORS DATABASE:\n", "").replace(
            "LIVE HOSPITALS DATABASE:\n", ""
        ).replace("LIVE PHARMACY CATALOG:\n", "")
    elif kb_citations:
        summary = " ".join(c.snippet for c in kb_citations if c.snippet)
        content = (
            f"{summary} You can use the navigation bar at the top of PulseCare to open that section directly."
        )
    else:
        content = (
            "I can help you check registered doctors, open slots, appointments, prescriptions, "
            "medical records, or pharmacy medicines. What would you like to check?"
        )
    return content, citations, route, False, suggested_actions


@router.post("/message", response_model=ChatOutput)
async def send_message(req: ChatInput, request: Request):
    start = time.time()
    sid, history = _get_or_create_session(req.session_id)
    auth_header = request.headers.get("Authorization")

    content, citations, route, is_emergency, actions = _generate_reply(
        req.message, history, auth_header=auth_header
    )
    history.append({"role": "user", "content": req.message})
    history.append({"role": "assistant", "content": content})
    if len(history) > _MAX_HISTORY_PER_SESSION:
        del history[:-_MAX_HISTORY_PER_SESSION]

    msg_id = _next_message_id()
    latency_ms = int((time.time() - start) * 1000)
    return ChatOutput(
        session_id=sid,
        message_id=msg_id,
        content=content,
        info_badge="verified" if citations else "general",
        citations=citations,
        route=route,
        latency_ms=latency_ms,
        is_emergency=is_emergency,
        suggested_actions=actions,
    )


@router.post("/stream")
async def stream_message(req: ChatInput, request: Request):
    start = time.time()
    sid, history = _get_or_create_session(req.session_id)
    auth_header = request.headers.get("Authorization")

    content, citations, route, is_emergency, actions = _generate_reply(
        req.message, history, auth_header=auth_header
    )
    history.append({"role": "user", "content": req.message})
    history.append({"role": "assistant", "content": content})
    if len(history) > _MAX_HISTORY_PER_SESSION:
        del history[:-_MAX_HISTORY_PER_SESSION]

    msg_id = _next_message_id()
    info_badge: Literal["verified", "general"] = "verified" if citations else "general"

    async def event_stream() -> AsyncGenerator[str, None]:
        meta_payload = {
            "session_id": sid,
            "route": route,
            "info_badge": info_badge,
            "is_emergency": is_emergency,
            "suggested_actions": actions,
        }
        yield f"event: metadata\ndata: {json.dumps(meta_payload)}\n\n"

        words = content.split(" ")
        for idx, word in enumerate(words):
            chunk = word if idx == 0 else " " + word
            yield f"event: token\ndata: {json.dumps({'token': chunk})}\n\n"
            await asyncio.sleep(0.012)

        if citations:
            yield f"event: citations\ndata: {json.dumps([c.model_dump() for c in citations])}\n\n"

        latency_ms = int((time.time() - start) * 1000)
        yield f"event: done\ndata: {json.dumps({'message_id': msg_id, 'latency_ms': latency_ms})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@router.post("/feedback")
async def submit_feedback(payload: FeedbackInput):
    _feedback_log.append(payload.model_dump())
    if len(_feedback_log) > 500:
        del _feedback_log[:-500]
    return {"status": "recorded"}


@router.delete("/sessions/{session_id}")
async def clear_session(session_id: str):
    _sessions.pop(session_id, None)
    return {"status": "cleared"}

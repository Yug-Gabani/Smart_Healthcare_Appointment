import json
import logging
import re
from typing import Dict, List, Optional, Tuple, TypedDict

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field, ValidationError, field_validator

from llm_factory import (
    active_model,
    active_provider,
    extract_text as _factory_extract_text,
    get_llm as _factory_get_llm,
)

load_dotenv()

log = logging.getLogger("pulsecare.consultation_graph")

LONG_TRANSCRIPT_CHAR_THRESHOLD = 2800
SHORT_TRANSCRIPT_CHAR_THRESHOLD = 450
CHUNK_MAX_CHARS = 2000
SAFETY_DISCLAIMER = (
    "AI-generated consultation summary. This is not a substitute for professional medical judgment."
)

_STRUCTURED_LINE_RE = re.compile(
    r"^\s*(?:\[(\d{1,2}:\d{2}(?::\d{2})?)\]\s*)?([^:()\n]+?)\s*\((DOCTOR|PATIENT)\)\s*:\s*(.+)$",
    re.IGNORECASE,
)

_FILLER_PHRASES = {
    "um",
    "uh",
    "umm",
    "uhh",
    "hmm",
    "hm",
    "ah",
    "oh",
    "ok",
    "okay",
    "hello",
    "hi",
    "hey",
    "hello doctor",
    "hi doctor",
    "can you hear me",
    "am i audible",
    "you are muted",
    "you're muted",
    "one second",
    "one moment",
    "just a second",
    "testing",
    "test",
}

_CLINICAL_SIGNAL_RE = re.compile(
    r"\b(pain|fever|cough|headache|dizzy|dizziness|nausea|vomit|rash|breath|breathing|"
    r"chest|heart|palpitation|glucose|sugar|pressure|bp|pulse|temp|temperature|symptom|"
    r"allergy|allergies|prescri\w*|medic\w*|tablet|capsule|syrup|dose|mg|ml|bpm|mmhg|"
    r"test|lab|ecg|ekg|scan|x-ray|follow[\s-]?up|avoid|monitor|rest|hydrat\w*|worse|"
    r"better|days?|weeks?|hours?|chills|throat|fatigue|swelling|infection)\b",
    re.IGNORECASE,
)

_VITAL_PATTERNS = [
    re.compile(r"\b\d{2,3}\s*/\s*\d{2,3}\b"),
    re.compile(r"\b\d{2,3}\s*bpm\b", re.IGNORECASE),
    re.compile(r"\b\d{2,3}(?:\.\d+)?\s*°\s*[FC]\b", re.IGNORECASE),
    re.compile(r"\b\d{2,3}\s*%\s*(?:SpO2|O2)\b", re.IGNORECASE),
]


class ConsultationState(TypedDict):
    patient_name: str
    doctor_name: str
    chief_complaint: str
    transcript: str
    doctor_notes: str
    clinician_observations: str
    clinician_prescribed_actions: str
    clinician_follow_up: str
    cleaned_transcript: str
    condensed_transcript: str
    key_points: List[str]
    needs_ai_synthesis: bool
    communication_summary: Optional[str]
    observations: Optional[str]
    doctor_advice: Optional[str]
    prescribed_actions: Optional[List[str]]
    follow_up: Optional[str]
    safety_disclaimer: Optional[str]


class ClinicalSummaryLLMOutput(BaseModel):
    """Strict Pydantic schema for validating the final LLM JSON summary."""

    communication_summary: str
    key_points: List[str] = Field(default_factory=list)
    observations: str
    doctor_advice: str
    prescribed_actions: List[str] = Field(default_factory=list)
    follow_up: str

    @field_validator("communication_summary", "observations", "doctor_advice", "follow_up", mode="before")
    @classmethod
    def _require_string(cls, v):
        if not isinstance(v, str):
            raise ValueError(f"Expected string, got {type(v).__name__}")
        cleaned = v.strip()
        if cleaned in {"NONE_PREFILLED", "(none recorded)"}:
            return ""
        return cleaned

    @field_validator("key_points", "prescribed_actions", mode="before")
    @classmethod
    def _require_string_list(cls, v):
        if not isinstance(v, list):
            raise ValueError(f"Expected array of strings, got {type(v).__name__}")
        out: List[str] = []
        for item in v:
            if not isinstance(item, str):
                raise ValueError(f"Expected string item in array, got {type(item).__name__}")
            s = item.strip()
            if s and s not in {"NONE_PREFILLED", "(none recorded)"}:
                out.append(s)
        return out


def get_llm():
    # Single consolidated synthesis + optional chunk condensation stays compact
    # and keeps per-request token cost predictable across providers.
    return _factory_get_llm(
        temperature=0.15,
        max_tokens=900,
        title="PulseCare Consultation Summary",
    )


def _extract_llm_text(resp) -> str:
    if resp is None:
        return ""
    if isinstance(resp, str):
        return resp.strip()
    return _factory_extract_text(resp).strip()


def _normalize_for_compare(text: str) -> str:
    return re.sub(r"[^\w\s]", "", text.lower()).strip()


def _parse_transcript_turns(raw_transcript: str) -> List[Dict[str, str]]:
    turns: List[Dict[str, str]] = []
    for raw_line in raw_transcript.replace("\r\n", "\n").splitlines():
        line = re.sub(r"\s+", " ", raw_line).strip()
        if not line:
            continue
        match = _STRUCTURED_LINE_RE.match(line)
        if match:
            time_str, speaker, role, text = match.groups()
            turns.append({
                "time": (time_str or "").strip(),
                "speaker": speaker.strip(),
                "role": role.strip().upper(),
                "text": text.strip(),
            })
        else:
            turns.append({
                "time": "",
                "speaker": "",
                "role": "",
                "text": line,
            })
    return turns


def _format_turn(turn: Dict[str, str]) -> str:
    text = turn["text"]
    if turn["speaker"] and turn["role"]:
        prefix = f"[{turn['time']}] " if turn["time"] else ""
        return f"{prefix}{turn['speaker']} ({turn['role']}): {text}"
    if turn["time"]:
        return f"[{turn['time']}] {text}"
    return text


def _split_transcript_chunks(text: str, max_chars: int = CHUNK_MAX_CHARS) -> List[str]:
    if not text:
        return []
    chunks: List[str] = []
    current_lines: List[str] = []
    current_len = 0

    for line in text.splitlines():
        line_len = len(line) + 1
        if current_lines and current_len + line_len > max_chars:
            chunks.append("\n".join(current_lines))
            current_lines = []
            current_len = 0

        if len(line) > max_chars:
            words = line.split(" ")
            buf: List[str] = []
            buf_len = 0
            for word in words:
                if buf and buf_len + len(word) + 1 > max_chars:
                    chunks.append(" ".join(buf))
                    buf = [word]
                    buf_len = len(word)
                else:
                    buf.append(word)
                    buf_len += len(word) + (1 if buf_len else 0)
            current_lines.append(" ".join(buf))
            current_len = len(current_lines[-1]) + 1
        else:
            current_lines.append(line)
            current_len += line_len

    chunks.append("\n".join(current_lines))
    return chunks


def _extractive_condense(cleaned_transcript: str, max_points: int = 8) -> Tuple[str, List[str]]:
    turns = _parse_transcript_turns(cleaned_transcript)
    if not turns:
        return "", []

    scored: List[Tuple[int, int, str]] = []
    seen_norm = set()

    for idx, turn in enumerate(turns):
        text = turn["text"].strip()
        norm = _normalize_for_compare(text)
        if not norm or norm in seen_norm:
            continue
        seen_norm.add(norm)

        score = 0
        if _CLINICAL_SIGNAL_RE.search(text):
            score += 3
        if re.search(r"\d", text):
            score += 2
        if "?" in text or len(text) >= 24:
            score += 1
        if turn["role"] == "DOCTOR":
            score += 1

        label = (
            f"{turn['speaker']} ({turn['role']}): {text}"
            if turn["speaker"] and turn["role"]
            else text
        )
        scored.append((score, idx, label))

    # Select top-scoring clinical lines, then restore chronological order
    selected = sorted(
        sorted(scored, key=lambda item: (-item[0], item[1]))[:max_points],
        key=lambda item: item[1],
    )
    points = [item[2] for item in selected]
    condensed = "\n".join(f"- {pt}" for pt in points)
    return condensed, points


def _parse_bullets(raw: str, max_points: int = 8) -> List[str]:
    points: List[str] = []
    seen = set()
    for line in raw.replace("\r\n", "\n").splitlines():
        cleaned = re.sub(r"^\s*(?:[-*•]+|\d+[.)])\s*", "", line).strip()
        if not cleaned or cleaned.startswith("```"):
            continue
        norm = _normalize_for_compare(cleaned)
        if norm and norm not in seen:
            seen.add(norm)
            points.append(cleaned)
        if len(points) >= max_points:
            break
    return points


# Node 1: Clean noisy Web Speech / chat transcripts (dedupe stutters, strip filler, merge fragments)
def clean_and_normalize_transcript(state: ConsultationState) -> dict:
    raw_transcript = (state.get("transcript") or "").strip()
    notes = (state.get("doctor_notes") or "").strip()
    obs = (state.get("clinician_observations") or "").strip()
    actions = (state.get("clinician_prescribed_actions") or "").strip()
    follow_up = (state.get("clinician_follow_up") or "").strip()

    if not raw_transcript:
        return {
            "cleaned_transcript": "",
            "condensed_transcript": "",
            "key_points": [],
            "needs_ai_synthesis": bool(notes or obs or actions or follow_up),
        }

    raw_turns = _parse_transcript_turns(raw_transcript)
    cleaned_turns: List[Dict[str, str]] = []

    for turn in raw_turns:
        text = turn["text"]
        norm = _normalize_for_compare(text)
        if not norm:
            continue
        if norm in _FILLER_PHRASES:
            continue

        if cleaned_turns:
            prev = cleaned_turns[-1]
            same_speaker = (
                prev["role"] == turn["role"]
                and prev["speaker"].lower() == turn["speaker"].lower()
            )
            if same_speaker:
                prev_norm = _normalize_for_compare(prev["text"])
                # Exact consecutive duplicate from same speaker
                if prev_norm == norm:
                    continue
                # Web Speech interim/prefix stutter where next turn extends the prior turn
                if len(prev_norm) >= 4 and norm.startswith(prev_norm) and len(norm) > len(prev_norm):
                    prev["text"] = text
                    if turn["time"]:
                        prev["time"] = turn["time"]
                    continue
                # Merge short adjacent bursts in the same minute from the same speaker
                if (
                    prev["time"] == turn["time"]
                    and len(prev["text"]) + len(text) + 1 <= 280
                ):
                    sep = " " if prev["text"].endswith((".", "!", "?")) else ". "
                    prev["text"] = f"{prev['text']}{sep}{text}"
                    continue

        cleaned_turns.append(dict(turn))

    cleaned_text = "\n".join(_format_turn(t) for t in cleaned_turns)
    log.info(
        "Transcript normalized | provider=%s model=%s original_chars=%d cleaned_chars=%d",
        active_provider(),
        active_model() or "none",
        len(raw_transcript),
        len(cleaned_text),
    )
    return {
        "cleaned_transcript": cleaned_text,
        "condensed_transcript": "",
        "key_points": [],
        "needs_ai_synthesis": bool(cleaned_text or notes or obs or actions or follow_up),
    }


def route_transcript_compression(state: ConsultationState) -> str:
    cleaned = (state.get("cleaned_transcript") or "").strip()
    if not cleaned:
        log.info("Routing path selected: skip_empty (cleaned_chars=0)")
        return "skip_empty"
    if len(cleaned) > LONG_TRANSCRIPT_CHAR_THRESHOLD:
        log.info(
            "Routing path selected: map_reduce_condense (cleaned_chars=%d > threshold=%d)",
            len(cleaned),
            LONG_TRANSCRIPT_CHAR_THRESHOLD,
        )
        return "map_reduce_condense"
    log.info(
        "Routing path selected: direct_synthesis (cleaned_chars=%d <= threshold=%d; condensation bypassed)",
        len(cleaned),
        LONG_TRANSCRIPT_CHAR_THRESHOLD,
    )
    return "direct_synthesis"


# Node 2A: Map-reduce transcript compression for long consultations
def map_reduce_condense_transcript(state: ConsultationState) -> dict:
    cleaned = (state.get("cleaned_transcript") or "").strip()
    if not cleaned:
        return {"condensed_transcript": "", "key_points": []}

    llm = get_llm()
    if not llm:
        log.warning(
            "LLM not configured (provider=%s) for long transcript (%d chars); using extractive condensation fallback",
            active_provider(),
            len(cleaned),
        )
        condensed, points = _extractive_condense(cleaned)
        return {"condensed_transcript": condensed, "key_points": points}

    chunks = _split_transcript_chunks(cleaned, max_chars=CHUNK_MAX_CHARS)
    log.info("Map-reduce condensation started | cleaned_chars=%d chunks=%d", len(cleaned), len(chunks))
    if len(chunks) <= 1:
        return condense_transcript(state)

    map_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You extract dense clinical facts from one segment of a telehealth transcript. "
            "Output 2-5 concise bullet points capturing only symptoms, timeline, vitals/measurements "
            "stated, clinician findings, treatments/tests, and follow-up plan. Drop greetings and filler. "
            "Never invent numbers or facts not in the segment.",
        ),
        (
            "user",
            "Chief Complaint: {chief_complaint}\nTranscript Segment:\n{chunk}\n\nConcise Clinical Bullets:",
        ),
    ])
    reduce_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Merge these chronological telehealth segment notes into 4-7 deduplicated, high-signal "
            "clinical bullet points covering the full call. Preserve exact numbers, drugs, and timelines. "
            "Do not invent facts.",
        ),
        (
            "user",
            "Patient: {patient_name}\nDoctor: {doctor_name}\nChief Complaint: {chief_complaint}\n\n"
            "Segment Notes:\n{segment_notes}\n\nOptimal Condensed Points:",
        ),
    ])

    try:
        complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()
        map_chain = map_prompt | llm
        map_inputs = [{"chief_complaint": complaint, "chunk": ch} for ch in chunks]
        mapped_resps = map_chain.batch(map_inputs)
        segment_notes = "\n\n".join(
            f"Segment {idx + 1}:\n{_extract_llm_text(resp)}"
            for idx, resp in enumerate(mapped_resps)
            if _extract_llm_text(resp)
        )
        if not segment_notes.strip():
            raise ValueError("Empty map output")

        reduce_chain = reduce_prompt | llm
        reduced_raw = _extract_llm_text(
            reduce_chain.invoke({
                "patient_name": state.get("patient_name") or "Patient",
                "doctor_name": state.get("doctor_name") or "Doctor",
                "chief_complaint": complaint,
                "segment_notes": segment_notes,
            })
        )
        points = _parse_bullets(reduced_raw, max_points=7)
        if not points:
            raise ValueError("No reduced bullet points parsed")
        condensed = "\n".join(f"- {pt}" for pt in points)
        log.info("Map-reduce condensation succeeded | bullets=%d condensed_chars=%d", len(points), len(condensed))
        log.debug("Map-reduce condensed output:\n%s", condensed)
        return {"condensed_transcript": condensed, "key_points": points}
    except Exception as exc:
        log.error("Map-reduce transcript condensation failed (%s); falling back to extractive condensation", exc)
        condensed, points = _extractive_condense(cleaned)
        return {"condensed_transcript": condensed, "key_points": points}


# Node 2B: Single-pass or zero-LLM transcript condensation for short/medium consultations
def condense_transcript(state: ConsultationState) -> dict:
    cleaned = (state.get("cleaned_transcript") or "").strip()
    if not cleaned:
        return {"condensed_transcript": "", "key_points": []}

    # For short transcripts, avoid an extra LLM round-trip by condensing deterministically.
    if len(cleaned) <= SHORT_TRANSCRIPT_CHAR_THRESHOLD:
        condensed, points = _extractive_condense(cleaned, max_points=6)
        return {"condensed_transcript": condensed, "key_points": points}

    llm = get_llm()
    if not llm:
        condensed, points = _extractive_condense(cleaned, max_points=7)
        return {"condensed_transcript": condensed, "key_points": points}

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Distill this cleaned telehealth transcript into 3-6 concise, high-signal clinical bullet points. "
            "Capture patient symptoms, timeline, clinical explanations, agreed medications/tests, and follow-up. "
            "Omit greetings and chit-chat. Never invent vitals, diagnoses, or drugs.",
        ),
        (
            "user",
            "Chief Complaint: {chief_complaint}\nCleaned Transcript:\n{cleaned_transcript}\n\n"
            "Condensed Clinical Bullets:",
        ),
    ])

    try:
        resp = (prompt | llm).invoke({
            "chief_complaint": (state.get("chief_complaint") or "Teleconsultation follow-up").strip(),
            "cleaned_transcript": cleaned,
        })
        points = _parse_bullets(_extract_llm_text(resp), max_points=6)
        if not points:
            condensed, points = _extractive_condense(cleaned, max_points=6)
            return {"condensed_transcript": condensed, "key_points": points}
        return {
            "condensed_transcript": "\n".join(f"- {pt}" for pt in points),
            "key_points": points,
        }
    except Exception as exc:
        log.warning("Transcript condensation failed (%s); falling back to extractive condensation", exc)
        condensed, points = _extractive_condense(cleaned, max_points=6)
        return {"condensed_transcript": condensed, "key_points": points}


def _deterministic_communication_summary(state: ConsultationState) -> str:
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()
    patient_name = (state.get("patient_name") or "Patient").strip()
    doctor_name = (state.get("doctor_name") or "Doctor").strip()
    notes = (state.get("doctor_notes") or "").strip()
    obs = (state.get("clinician_observations") or "").strip()
    actions = (state.get("clinician_prescribed_actions") or "").strip()
    follow_up = (state.get("clinician_follow_up") or "").strip()
    points = state.get("key_points") or []

    parts = [f"Video telehealth consultation conducted between {patient_name} and {doctor_name} regarding '{complaint}'."]
    if points:
        digest = "; ".join(points[:4])
        parts.append(f"Key discussion highlights: {digest}.")
    if obs:
        parts.append(f"Recorded observations: {obs}")
    if notes:
        parts.append(f"Clinician advice: {notes}")
    if actions:
        parts.append(f"Prescribed actions: {actions}")
    if follow_up:
        parts.append(f"Follow-up plan: {follow_up}")
    return " ".join(parts)


def _split_clinician_actions(raw_actions: str) -> List[str]:
    text = (raw_actions or "").strip()
    if not text:
        return []
    lines = [line.strip(" \t-•*") for line in text.splitlines() if line.strip(" \t-•*")]
    return lines if lines else [text]


def _deterministic_synthesis(state: ConsultationState) -> dict:
    notes = (state.get("doctor_notes") or "").strip()
    clinician_obs = (state.get("clinician_observations") or "").strip()
    clinician_actions = (state.get("clinician_prescribed_actions") or "").strip()
    clinician_follow_up = (state.get("clinician_follow_up") or "").strip()
    cleaned = (state.get("cleaned_transcript") or "").strip()
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()

    if clinician_obs:
        observations = clinician_obs
    elif notes:
        observations = f"Telehealth assessment for {complaint}. Clinician notes: {notes}"
    elif cleaned:
        observations = f"Visual and symptom assessment conducted over secure telehealth for {complaint}."
    else:
        observations = ""

    doctor_advice = notes or (
        "Follow clinician guidance discussed during the consultation." if cleaned else ""
    )

    follow_up = clinician_follow_up

    log.info("Summary generated via deterministic fallback (source=deterministic_fallback)")
    return {
        "communication_summary": _deterministic_communication_summary(state),
        "observations": observations,
        "doctor_advice": doctor_advice,
        "prescribed_actions": _split_clinician_actions(clinician_actions),
        "follow_up": follow_up,
    }


def _strip_markdown_fences(raw: str) -> str:
    text = (raw or "").strip()
    text = re.sub(r"^```(?:json|text)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def _validate_summary_response(raw: str) -> Tuple[Optional[dict], Optional[str]]:
    """
    Parse and strictly validate LLM JSON output using ClinicalSummaryLLMOutput.
    Returns (validated_dict, error_reason). Never silently coerces invalid types.
    """
    if not raw or not raw.strip():
        return None, "Empty LLM response"

    stripped = _strip_markdown_fences(raw)
    json_match = re.search(r"\{.*\}", stripped, re.DOTALL)
    if not json_match:
        return None, "No JSON object found in LLM response"

    try:
        payload = json.loads(json_match.group(0))
    except json.JSONDecodeError as exc:
        return None, f"Malformed JSON: {exc}"

    try:
        model = ClinicalSummaryLLMOutput.model_validate(payload)
    except ValidationError as exc:
        return None, f"Schema validation failed: {exc}"

    return {
        "communication_summary": model.communication_summary,
        "key_points": model.key_points[:5],
        "observations": model.observations,
        "doctor_advice": model.doctor_advice,
        "prescribed_actions": model.prescribed_actions,
        "follow_up": model.follow_up,
    }, None


def _parse_summary_response(raw: str, state: ConsultationState) -> Optional[dict]:
    parsed, err = _validate_summary_response(raw)
    if err:
        log.warning("Summary JSON validation rejected output: %s", err)
    return parsed


# Node 3: Single consolidated structured synthesis (full cleaned transcript or map-reduce bullets)
def synthesize_clinical_summary(state: ConsultationState) -> dict:
    if not state.get("needs_ai_synthesis"):
        log.info("Skipping LLM synthesis: no transcript or clinician inputs (source=deterministic_fallback)")
        return _deterministic_synthesis(state)

    llm = get_llm()
    if not llm:
        log.warning(
            "LLM unavailable (provider=%s model=%s); using deterministic fallback (source=deterministic_fallback)",
            active_provider(),
            active_model() or "none",
        )
        return _deterministic_synthesis(state)

    cleaned = (state.get("cleaned_transcript") or "").strip()
    condensed_bullets = (state.get("condensed_transcript") or "").strip()
    if cleaned and len(cleaned) <= LONG_TRANSCRIPT_CHAR_THRESHOLD:
        synthesis_input = cleaned
        input_mode = "full_cleaned_transcript"
    else:
        synthesis_input = condensed_bullets or cleaned
        input_mode = "map_reduce_condensed" if condensed_bullets else "full_cleaned_transcript"

    log.info(
        "Final synthesis input prepared | provider=%s model=%s mode=%s input_chars=%d",
        active_provider(),
        active_model() or "none",
        input_mode,
        len(synthesis_input),
    )
    log.debug("Final synthesis input payload:\n%s", synthesis_input)

    notes = (state.get("doctor_notes") or "").strip()
    obs = (state.get("clinician_observations") or "").strip()
    actions = (state.get("clinician_prescribed_actions") or "").strip()
    follow_up = (state.get("clinician_follow_up") or "").strip()
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()
    patient_name = (state.get("patient_name") or "Patient").strip()
    doctor_name = (state.get("doctor_name") or "Doctor").strip()

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a clinical documentation specialist for a telehealth platform. Accuracy is strictly more important than sounding comprehensive.\n"
            "Using ONLY the consultation dialogue and clinician-entered records below, return a single valid JSON object (no markdown fences) with exact types:\n"
            '- "communication_summary": string — one concise natural-language paragraph summarizing the consultation (NO bullet points and NO "Key Takeaways" section inside this field)\n'
            '- "key_points": array of 3-5 concise bullet strings capturing distinct clinical takeaways (not a repetition of communication_summary)\n'
            '- "observations": string — if Clinician Observations is NONE_PREFILLED, extract patient-reported symptoms, duration, severity, medical history, and pertinent negative findings clearly attributed as patient-reported; otherwise repeat Clinician Observations verbatim\n'
            '- "doctor_advice": string — if Doctor Notes is NONE_PREFILLED, summarize recommendations and cautious clinical reasoning explicitly stated by the doctor; otherwise repeat Doctor Notes verbatim\n'
            '- "prescribed_actions": array of strings — if Prescribed Actions is NONE_PREFILLED, list only medications, tests, or self-care actions explicitly recommended by the doctor (exact names, dosages, frequencies); otherwise split Prescribed Actions into an array of strings. Return [] if none were discussed\n'
            '- "follow_up": string — if Follow-Up Plan is NONE_PREFILLED, state only follow-up instructions and emergency warning signs explicitly discussed in the conversation; otherwise repeat Follow-Up Plan verbatim. Return "" if none were discussed\n'
            "CLINICAL ACCURACY RULES:\n"
            "1. Never invent symptoms, medical history, diagnoses, medications, test results, or vital signs (BP, HR, SpO2, temperature).\n"
            "2. Clearly distinguish patient-reported information from doctor observations and recommendations.\n"
            '3. Never present possible contributing factors as confirmed causes; use cautious phrasing like "may contribute to" or "potential contributing factors".\n'
            "4. Preserve important negative findings explicitly discussed (e.g. no fever, no vomiting, no known drug allergies).\n"
            "5. Preserve exact medication names, dosages, frequencies, durations, severity ratings, and numerical values.\n"
            "6. Do not convert a doctor suggestion (e.g. considering a test in-person) into a confirmed prescription.\n"
            '7. Use "" for empty string fields and [] for empty array fields. Never output NONE_PREFILLED or (none recorded).\n'
            "8. Never invent follow-up timelines or red-flag warning signs not discussed in the dialogue.\n"
            "9. Never state a definitive diagnosis unless explicitly established by the clinician.",
        ),
        (
            "user",
            "Patient: {patient_name}\n"
            "Doctor: {doctor_name}\n"
            "Chief Complaint: {chief_complaint}\n"
            "Clinician Observations / Vitals: {clinician_observations}\n"
            "Doctor Notes / Advice: {doctor_notes}\n"
            "Prescribed Actions: {clinician_prescribed_actions}\n"
            "Follow-Up Plan: {clinician_follow_up}\n"
            "Consultation Dialogue:\n{condensed_transcript}\n\n"
            "Return JSON:",
        ),
    ])

    invoke_vars = {
        "patient_name": patient_name,
        "doctor_name": doctor_name,
        "chief_complaint": complaint,
        "clinician_observations": obs or "NONE_PREFILLED",
        "doctor_notes": notes or "NONE_PREFILLED",
        "clinician_prescribed_actions": actions or "NONE_PREFILLED",
        "clinician_follow_up": follow_up or "NONE_PREFILLED",
        "condensed_transcript": synthesis_input or "(no transcript captured)",
    }

    try:
        resp = (prompt | llm).invoke(invoke_vars)
        raw = _extract_llm_text(resp)
        log.info("Raw final LLM response received | chars=%d", len(raw))
        log.debug("Raw final LLM response:\n%s", raw)

        parsed, err = _validate_summary_response(raw)
        if err:
            log.warning("Initial LLM JSON validation failed (%s); attempting controlled retry", err)
            repair_prompt = ChatPromptTemplate.from_messages([
                (
                    "system",
                    "Your previous response failed strict JSON schema validation: {error_reason}.\n"
                    "Return ONLY a single valid JSON object (no markdown fences) with keys: "
                    "communication_summary (string), key_points (array of strings), observations (string), "
                    "doctor_advice (string), prescribed_actions (array of strings), follow_up (string).",
                ),
                ("user", "Previous invalid output:\n{bad_output}\n\nReturn valid JSON:"),
            ])
            retry_resp = (repair_prompt | llm).invoke({
                "error_reason": err,
                "bad_output": raw[:3000],
            })
            retry_raw = _extract_llm_text(retry_resp)
            log.info("Retry raw LLM response received | chars=%d", len(retry_raw))
            log.debug("Retry raw LLM response:\n%s", retry_raw)
            parsed, retry_err = _validate_summary_response(retry_raw)
            if retry_err:
                log.error("Retry JSON validation also failed (%s); using deterministic fallback (source=deterministic_fallback)", retry_err)
                return _deterministic_synthesis(state)

        log.info("JSON parsing and Pydantic validation succeeded (source=llm)")
        fallback = _deterministic_synthesis(state)
        return {
            "communication_summary": parsed["communication_summary"] or fallback["communication_summary"],
            "key_points": parsed["key_points"] or (state.get("key_points") or []),
            "observations": parsed["observations"],
            "doctor_advice": parsed["doctor_advice"],
            "prescribed_actions": parsed["prescribed_actions"],
            "follow_up": parsed["follow_up"],
        }
    except Exception as exc:
        log.error("Consolidated consultation synthesis failed (%s); using deterministic fallback (source=deterministic_fallback)", exc)
        return _deterministic_synthesis(state)


def _contains_unverified_vitals(candidate: str, source_text: str) -> bool:
    if not candidate:
        return False
    source_norm = re.sub(r"\s+", "", source_text.lower())
    for pattern in _VITAL_PATTERNS:
        for match in pattern.findall(candidate):
            token_norm = re.sub(r"\s+", "", match.lower())
            if token_norm not in source_norm:
                return True
    return False


# Node 4: Verification & guardrail node enforcing clinician precedence and blocking hallucinated vitals
def verify_and_enforce_guardrails(state: ConsultationState) -> dict:
    clinician_obs = (state.get("clinician_observations") or "").strip()
    notes = (state.get("doctor_notes") or "").strip()
    clinician_actions = (state.get("clinician_prescribed_actions") or "").strip()
    clinician_follow_up = (state.get("clinician_follow_up") or "").strip()
    cleaned = (state.get("cleaned_transcript") or "").strip()
    complaint = (state.get("chief_complaint") or "Teleconsultation follow-up").strip()

    source_text = "\n".join(filter(None, [cleaned, notes, clinician_obs, clinician_actions, clinician_follow_up]))

    observations = clinician_obs if clinician_obs else (state.get("observations") or "").strip()
    if not clinician_obs and _contains_unverified_vitals(observations, source_text):
        log.warning("Guardrail blocked unverified vital signs in observations")
        observations = (
            f"Visual and symptom assessment conducted over secure telehealth for {complaint}."
            if cleaned
            else ""
        )

    doctor_advice = notes if notes else (state.get("doctor_advice") or "").strip()

    if clinician_actions:
        prescribed_actions = _split_clinician_actions(clinician_actions)
    else:
        raw_pa = state.get("prescribed_actions")
        if isinstance(raw_pa, list):
            prescribed_actions = [str(item).strip() for item in raw_pa if str(item).strip()]
        else:
            prescribed_actions = []

    follow_up = (
        clinician_follow_up if clinician_follow_up else (state.get("follow_up") or "").strip()
    )

    comm_summary = (state.get("communication_summary") or "").strip()
    comm_summary = re.sub(r"^```(?:json|text)?\s*|\s*```$", "", comm_summary, flags=re.IGNORECASE).strip()
    # Strip any duplicate "Key Takeaways:" section if an LLM included one inside communication_summary
    comm_summary = re.split(r"\n\s*(?:Key Takeaways|Key discussion highlights)\s*:", comm_summary, maxsplit=1, flags=re.IGNORECASE)[0].strip()
    if not comm_summary:
        comm_summary = _deterministic_communication_summary(state)

    key_points = [str(p).strip() for p in (state.get("key_points") or []) if str(p).strip()][:5]

    condensed = (state.get("condensed_transcript") or "").strip()
    if not condensed and key_points:
        condensed = "\n".join(f"- {pt}" for pt in key_points)

    return {
        "condensed_transcript": condensed,
        "key_points": key_points,
        "communication_summary": comm_summary,
        "observations": observations,
        "doctor_advice": doctor_advice,
        "prescribed_actions": prescribed_actions,
        "follow_up": follow_up,
        "safety_disclaimer": SAFETY_DISCLAIMER,
    }


def build_consultation_summary_graph():
    builder = StateGraph(ConsultationState)

    builder.add_node("clean_and_normalize_transcript", clean_and_normalize_transcript)
    builder.add_node("map_reduce_condense_transcript", map_reduce_condense_transcript)
    builder.add_node("condense_transcript", condense_transcript)
    builder.add_node("synthesize_clinical_summary", synthesize_clinical_summary)
    builder.add_node("verify_and_enforce_guardrails", verify_and_enforce_guardrails)

    builder.add_edge(START, "clean_and_normalize_transcript")
    builder.add_conditional_edges(
        "clean_and_normalize_transcript",
        route_transcript_compression,
        {
            "map_reduce_condense": "map_reduce_condense_transcript",
            "direct_synthesis": "synthesize_clinical_summary",
            "condense": "condense_transcript",
            "skip_empty": "synthesize_clinical_summary",
        },
    )
    builder.add_edge("map_reduce_condense_transcript", "synthesize_clinical_summary")
    builder.add_edge("condense_transcript", "synthesize_clinical_summary")
    builder.add_edge("synthesize_clinical_summary", "verify_and_enforce_guardrails")
    builder.add_edge("verify_and_enforce_guardrails", END)

    return builder.compile()


consultation_graph = build_consultation_summary_graph()

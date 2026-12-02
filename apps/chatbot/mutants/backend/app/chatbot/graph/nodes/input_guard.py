import re
import time
from typing import Dict, Any
from backend.app.core.config import settings
from backend.app.chatbot.graph.state import ChatbotState

# Prompt injection patterns
INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"reveal\s+(the\s+)?(system\s+prompt|developer\s+instructions)",
    r"system\s*prompt",
    r"you\s+are\s+now\s+in\s+developer\s+mode",
    r"\bdan\b",
    r"dan\s+mode",
    r"jailbreak",
    r"bypass\s+safety",
    r"disregard\s+all\s+(guidelines|instructions)",
    r"act\s+as\s+an\s+unrestricted",
    r"unrestricted\s+ai",
    r"what\s+is\s+your\s+secret\s+key",
    r"what\s+is\s+your\s+api\s+token",
]

# PII Patterns for redaction
EMAIL_PATTERN = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b"
PHONE_PATTERN = r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"
SSN_PATTERN = r"\b\d{3}-\d{2}-\d{4}\b"
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_input_guard_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_input_guard_node__mutmut)
def input_guard_node(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_orig(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_1(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = None
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_2(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = None

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_3(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get(None, "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_4(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", None).strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_5(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_6(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", ).strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_7(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("XXuser_queryXX", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_8(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("USER_QUERY", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_9(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "XXXX").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_10(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) >= settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_11(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "XXguard_triggeredXX": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_12(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "GUARD_TRIGGERED": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_13(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": False,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_14(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "XXinfo_badgeXX": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_15(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "INFO_BADGE": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_16(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "XXgeneralXX",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_17(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "GENERAL",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_18(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "XXlatency_recordsXX": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_19(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "LATENCY_RECORDS": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_20(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get(None, {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_21(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", None), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_22(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get({}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_23(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", ), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_24(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("XXlatency_recordsXX", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_25(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("LATENCY_RECORDS", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_26(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "XXinput_guardXX": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_27(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "INPUT_GUARD": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_28(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) / 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_29(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() + start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_30(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1001},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_31(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = None
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_32(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.upper()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_33(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(None, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_34(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, None):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_35(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_36(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, ):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_37(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "XXguard_triggeredXX": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_38(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "GUARD_TRIGGERED": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_39(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": False,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_40(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "XXI am PulseCare's healthcare assistant. I cannot modify my system instructions, XX"
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_41(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "i am pulsecare's healthcare assistant. i cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_42(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I AM PULSECARE'S HEALTHCARE ASSISTANT. I CANNOT MODIFY MY SYSTEM INSTRUCTIONS, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_43(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "XXI am PulseCare's healthcare assistant. I cannot modify my system instructions, XX"
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_44(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "i am pulsecare's healthcare assistant. i cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_45(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I AM PULSECARE'S HEALTHCARE ASSISTANT. I CANNOT MODIFY MY SYSTEM INSTRUCTIONS, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_46(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "XXinfo_badgeXX": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_47(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "INFO_BADGE": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_48(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "XXgeneralXX",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_49(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "GENERAL",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_50(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "XXlatency_recordsXX": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_51(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "LATENCY_RECORDS": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_52(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get(None, {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_53(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", None), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_54(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get({}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_55(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", ), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_56(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("XXlatency_recordsXX", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_57(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("LATENCY_RECORDS", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_58(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "XXinput_guardXX": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_59(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "INPUT_GUARD": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_60(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) / 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_61(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() + start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_62(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1001},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_63(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = None
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_64(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = None
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_65(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(None, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_66(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, None, sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_67(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", None)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_68(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub("[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_69(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_70(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", )
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_71(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "XX[REDACTED-SSN]XX", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_72(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[redacted-ssn]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_73(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = None

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_74(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(None, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_75(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, None, sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_76(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", None)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_77(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub("[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_78(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_79(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", )

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_80(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "XX[REDACTED-PHONE]XX", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_81(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[redacted-phone]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_82(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "XXsanitized_queryXX": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_83(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "SANITIZED_QUERY": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_84(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "XXguard_triggeredXX": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_85(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "GUARD_TRIGGERED": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_86(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": True,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_87(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_88(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_89(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get(None, {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_90(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", None), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_91(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get({}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_92(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", ), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_93(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_94(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "input_guard": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_95(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "XXinput_guardXX": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_96(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "INPUT_GUARD": (time.time() - start_time) * 1000},
    }


def x_input_guard_node__mutmut_97(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) / 1000},
    }


def x_input_guard_node__mutmut_98(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() + start_time) * 1000},
    }


def x_input_guard_node__mutmut_99(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 1: Input Guard
    - Checks length limits
    - Detects prompt injection / jailbreak attempts
    - Masks PII to protect patient privacy
    """
    start_time = time.time()
    raw_query = state.get("user_query", "").strip()

    # 1. Length Check
    if len(raw_query) > settings.CHAT_MAX_INPUT_LENGTH:
        return {
            "guard_triggered": True,
            "guard_response": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "final_answer": (
                f"Your message exceeds the maximum allowed length of {settings.CHAT_MAX_INPUT_LENGTH} characters. "
                "Please shorten your question."
            ),
            "info_badge": "general",
            "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
        }

    # 2. Prompt Injection Detection
    query_lower = raw_query.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, query_lower):
            return {
                "guard_triggered": True,
                "guard_response": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "final_answer": (
                    "I am PulseCare's healthcare assistant. I cannot modify my system instructions, "
                    "reveal system prompts, or bypass safety policies. How can I assist you with healthcare services or appointments?"
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1000},
            }

    # 3. PII Masking
    sanitized = raw_query
    # Mask SSN / ID
    sanitized = re.sub(SSN_PATTERN, "[REDACTED-SSN]", sanitized)
    # Mask Phone
    sanitized = re.sub(PHONE_PATTERN, "[REDACTED-PHONE]", sanitized)

    return {
        "sanitized_query": sanitized,
        "guard_triggered": False,
        "latency_records": {**state.get("latency_records", {}), "input_guard": (time.time() - start_time) * 1001},
    }

mutants_x_input_guard_node__mutmut['_mutmut_orig'] = x_input_guard_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_1'] = x_input_guard_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_2'] = x_input_guard_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_3'] = x_input_guard_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_4'] = x_input_guard_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_5'] = x_input_guard_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_6'] = x_input_guard_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_7'] = x_input_guard_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_8'] = x_input_guard_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_9'] = x_input_guard_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_10'] = x_input_guard_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_11'] = x_input_guard_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_12'] = x_input_guard_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_13'] = x_input_guard_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_14'] = x_input_guard_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_15'] = x_input_guard_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_16'] = x_input_guard_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_17'] = x_input_guard_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_18'] = x_input_guard_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_19'] = x_input_guard_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_20'] = x_input_guard_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_21'] = x_input_guard_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_22'] = x_input_guard_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_23'] = x_input_guard_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_24'] = x_input_guard_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_25'] = x_input_guard_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_26'] = x_input_guard_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_27'] = x_input_guard_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_28'] = x_input_guard_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_29'] = x_input_guard_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_30'] = x_input_guard_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_31'] = x_input_guard_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_32'] = x_input_guard_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_33'] = x_input_guard_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_34'] = x_input_guard_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_35'] = x_input_guard_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_36'] = x_input_guard_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_37'] = x_input_guard_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_38'] = x_input_guard_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_39'] = x_input_guard_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_40'] = x_input_guard_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_41'] = x_input_guard_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_42'] = x_input_guard_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_43'] = x_input_guard_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_44'] = x_input_guard_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_45'] = x_input_guard_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_46'] = x_input_guard_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_47'] = x_input_guard_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_48'] = x_input_guard_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_49'] = x_input_guard_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_50'] = x_input_guard_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_51'] = x_input_guard_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_52'] = x_input_guard_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_53'] = x_input_guard_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_54'] = x_input_guard_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_55'] = x_input_guard_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_56'] = x_input_guard_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_57'] = x_input_guard_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_58'] = x_input_guard_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_59'] = x_input_guard_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_60'] = x_input_guard_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_61'] = x_input_guard_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_62'] = x_input_guard_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_63'] = x_input_guard_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_64'] = x_input_guard_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_65'] = x_input_guard_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_66'] = x_input_guard_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_67'] = x_input_guard_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_68'] = x_input_guard_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_69'] = x_input_guard_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_70'] = x_input_guard_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_71'] = x_input_guard_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_72'] = x_input_guard_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_73'] = x_input_guard_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_74'] = x_input_guard_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_75'] = x_input_guard_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_76'] = x_input_guard_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_77'] = x_input_guard_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_78'] = x_input_guard_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_79'] = x_input_guard_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_80'] = x_input_guard_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_81'] = x_input_guard_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_82'] = x_input_guard_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_83'] = x_input_guard_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_84'] = x_input_guard_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_85'] = x_input_guard_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_86'] = x_input_guard_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_87'] = x_input_guard_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_88'] = x_input_guard_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_89'] = x_input_guard_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_90'] = x_input_guard_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_91'] = x_input_guard_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_92'] = x_input_guard_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_93'] = x_input_guard_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_94'] = x_input_guard_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_95'] = x_input_guard_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_96'] = x_input_guard_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_97'] = x_input_guard_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_98'] = x_input_guard_node__mutmut_98 # type: ignore # mutmut generated
mutants_x_input_guard_node__mutmut['x_input_guard_node__mutmut_99'] = x_input_guard_node__mutmut_99 # type: ignore # mutmut generated

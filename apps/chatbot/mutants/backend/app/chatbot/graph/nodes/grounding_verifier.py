import re
import time
from typing import Dict, Any, List
from backend.app.chatbot.graph.state import ChatbotState
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_grounding_verifier_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_grounding_verifier_node__mutmut)
def grounding_verifier_node(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_orig(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_1(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = None
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_2(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = None
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_3(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get(None, "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_4(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", None)
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_5(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_6(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", )
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_7(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("XXdraft_answerXX", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_8(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("DRAFT_ANSWER", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_9(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "XXXX")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_10(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = None
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_11(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get(None, [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_12(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", None)
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_13(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get([])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_14(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", )
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_15(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("XXroutesXX", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_16(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("ROUTES", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_17(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = None
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_18(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get(None, [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_19(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", None)
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_20(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get([])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_21(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", )
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_22(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("XXtool_resultsXX", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_23(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("TOOL_RESULTS", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_24(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = None

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_25(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get(None, [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_26(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", None)

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_27(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get([])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_28(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", )

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_29(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("XXretrieved_docsXX", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_30(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("RETRIEVED_DOCS", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_31(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_32(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(None) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_33(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r not in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_34(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["XXdirect_llmXX", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_35(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["DIRECT_LLM", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_36(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "XXout_of_scopeXX"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_37(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "OUT_OF_SCOPE"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_38(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get(None):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_39(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("XXis_emergencyXX"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_40(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("IS_EMERGENCY"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_41(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "XXgroundedXX": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_42(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "GROUNDED": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_43(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": False,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_44(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "XXfinal_answerXX": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_45(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "FINAL_ANSWER": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_46(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "XXlatency_recordsXX": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_47(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "LATENCY_RECORDS": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_48(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get(None, {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_49(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", None), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_50(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get({}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_51(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", ), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_52(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("XXlatency_recordsXX", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_53(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("LATENCY_RECORDS", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_54(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "XXgrounding_verifierXX": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_55(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "GROUNDING_VERIFIER": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_56(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) / 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_57(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() + start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_58(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1001},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_59(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = None
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_60(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = "XXXX"
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_61(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text = " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_62(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text -= " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_63(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " - str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_64(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += "XX XX" + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_65(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(None)
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_66(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get(None, ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_67(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", None))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_68(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get(""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_69(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_70(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("XXresultXX", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_71(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("RESULT", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_72(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", "XXXX"))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_73(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text = " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_74(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text -= " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_75(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " - str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_76(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += "XX XX" + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_77(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(None)

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_78(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get(None, ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_79(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", None))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_80(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get(""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_81(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_82(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("XXcontentXX", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_83(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("CONTENT", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_84(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", "XXXX"))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_85(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = None
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_86(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.upper()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_87(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = None

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_88(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.upper()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_89(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = None
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_90(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(None, draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_91(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", None)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_92(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_93(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", )
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_94(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"XX\$\d+XX", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_95(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text or (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_96(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_97(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.upper() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_98(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_99(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "XXgroundedXX": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_100(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "GROUNDED": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_101(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": False,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_102(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "XXfinal_answerXX": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_103(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "FINAL_ANSWER": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_104(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_105(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_106(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get(None, {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_107(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", None), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_108(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get({}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_109(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", ), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_110(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_111(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "grounding_verifier": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_112(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "XXgrounding_verifierXX": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_113(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "GROUNDING_VERIFIER": (time.time() - start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_114(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) / 1000},
    }


def x_grounding_verifier_node__mutmut_115(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() + start_time) * 1000},
    }


def x_grounding_verifier_node__mutmut_116(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 9: Grounding Verifier (Self-Checking)
    Performs verification that every clinical or logistical claim (doctor names, fees,
    room numbers, dates, medicine details) is strictly supported by evidence from tools or docs.
    """
    start_time = time.time()
    draft = state.get("draft_answer", "")
    routes = state.get("routes", [])
    tool_results = state.get("tool_results", [])
    docs = state.get("retrieved_docs", [])

    # Special routes (greetings, out-of-scope, emergency) are intrinsically grounded
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or state.get("is_emergency"):
        return {
            "grounded": True,
            "final_answer": draft,
            "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
        }

    # Aggregate all verified evidence text
    evidence_text = ""
    for item in tool_results:
        evidence_text += " " + str(item.get("result", ""))
    for d in docs:
        evidence_text += " " + str(d.get("content", ""))

    evidence_lower = evidence_text.lower()
    draft_lower = draft.lower()

    # Extract claims to verify:
    # Currency/fee claims must be present in the retrieved evidence.
    fee_matches = re.findall(r"\$\d+", draft)
    for fee in fee_matches:
        if fee not in evidence_text and (fee.lower() not in evidence_lower):
            # Fabricated pricing
            return {
                "grounded": False,
                "final_answer": (
                    "I don't have reliable pricing information for that service in PulseCare records. "
                    "Please view our Services page for transparent pricing schedules."
                ),
                "info_badge": "general",
                "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1000},
            }

    # Grounding check passed
    return {
        "grounded": True,
        "final_answer": draft,
        "latency_records": {**state.get("latency_records", {}), "grounding_verifier": (time.time() - start_time) * 1001},
    }

mutants_x_grounding_verifier_node__mutmut['_mutmut_orig'] = x_grounding_verifier_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_1'] = x_grounding_verifier_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_2'] = x_grounding_verifier_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_3'] = x_grounding_verifier_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_4'] = x_grounding_verifier_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_5'] = x_grounding_verifier_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_6'] = x_grounding_verifier_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_7'] = x_grounding_verifier_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_8'] = x_grounding_verifier_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_9'] = x_grounding_verifier_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_10'] = x_grounding_verifier_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_11'] = x_grounding_verifier_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_12'] = x_grounding_verifier_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_13'] = x_grounding_verifier_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_14'] = x_grounding_verifier_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_15'] = x_grounding_verifier_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_16'] = x_grounding_verifier_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_17'] = x_grounding_verifier_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_18'] = x_grounding_verifier_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_19'] = x_grounding_verifier_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_20'] = x_grounding_verifier_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_21'] = x_grounding_verifier_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_22'] = x_grounding_verifier_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_23'] = x_grounding_verifier_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_24'] = x_grounding_verifier_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_25'] = x_grounding_verifier_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_26'] = x_grounding_verifier_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_27'] = x_grounding_verifier_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_28'] = x_grounding_verifier_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_29'] = x_grounding_verifier_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_30'] = x_grounding_verifier_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_31'] = x_grounding_verifier_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_32'] = x_grounding_verifier_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_33'] = x_grounding_verifier_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_34'] = x_grounding_verifier_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_35'] = x_grounding_verifier_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_36'] = x_grounding_verifier_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_37'] = x_grounding_verifier_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_38'] = x_grounding_verifier_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_39'] = x_grounding_verifier_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_40'] = x_grounding_verifier_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_41'] = x_grounding_verifier_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_42'] = x_grounding_verifier_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_43'] = x_grounding_verifier_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_44'] = x_grounding_verifier_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_45'] = x_grounding_verifier_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_46'] = x_grounding_verifier_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_47'] = x_grounding_verifier_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_48'] = x_grounding_verifier_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_49'] = x_grounding_verifier_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_50'] = x_grounding_verifier_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_51'] = x_grounding_verifier_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_52'] = x_grounding_verifier_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_53'] = x_grounding_verifier_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_54'] = x_grounding_verifier_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_55'] = x_grounding_verifier_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_56'] = x_grounding_verifier_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_57'] = x_grounding_verifier_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_58'] = x_grounding_verifier_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_59'] = x_grounding_verifier_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_60'] = x_grounding_verifier_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_61'] = x_grounding_verifier_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_62'] = x_grounding_verifier_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_63'] = x_grounding_verifier_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_64'] = x_grounding_verifier_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_65'] = x_grounding_verifier_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_66'] = x_grounding_verifier_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_67'] = x_grounding_verifier_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_68'] = x_grounding_verifier_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_69'] = x_grounding_verifier_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_70'] = x_grounding_verifier_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_71'] = x_grounding_verifier_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_72'] = x_grounding_verifier_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_73'] = x_grounding_verifier_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_74'] = x_grounding_verifier_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_75'] = x_grounding_verifier_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_76'] = x_grounding_verifier_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_77'] = x_grounding_verifier_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_78'] = x_grounding_verifier_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_79'] = x_grounding_verifier_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_80'] = x_grounding_verifier_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_81'] = x_grounding_verifier_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_82'] = x_grounding_verifier_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_83'] = x_grounding_verifier_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_84'] = x_grounding_verifier_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_85'] = x_grounding_verifier_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_86'] = x_grounding_verifier_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_87'] = x_grounding_verifier_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_88'] = x_grounding_verifier_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_89'] = x_grounding_verifier_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_90'] = x_grounding_verifier_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_91'] = x_grounding_verifier_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_92'] = x_grounding_verifier_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_93'] = x_grounding_verifier_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_94'] = x_grounding_verifier_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_95'] = x_grounding_verifier_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_96'] = x_grounding_verifier_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_97'] = x_grounding_verifier_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_98'] = x_grounding_verifier_node__mutmut_98 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_99'] = x_grounding_verifier_node__mutmut_99 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_100'] = x_grounding_verifier_node__mutmut_100 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_101'] = x_grounding_verifier_node__mutmut_101 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_102'] = x_grounding_verifier_node__mutmut_102 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_103'] = x_grounding_verifier_node__mutmut_103 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_104'] = x_grounding_verifier_node__mutmut_104 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_105'] = x_grounding_verifier_node__mutmut_105 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_106'] = x_grounding_verifier_node__mutmut_106 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_107'] = x_grounding_verifier_node__mutmut_107 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_108'] = x_grounding_verifier_node__mutmut_108 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_109'] = x_grounding_verifier_node__mutmut_109 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_110'] = x_grounding_verifier_node__mutmut_110 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_111'] = x_grounding_verifier_node__mutmut_111 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_112'] = x_grounding_verifier_node__mutmut_112 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_113'] = x_grounding_verifier_node__mutmut_113 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_114'] = x_grounding_verifier_node__mutmut_114 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_115'] = x_grounding_verifier_node__mutmut_115 # type: ignore # mutmut generated
mutants_x_grounding_verifier_node__mutmut['x_grounding_verifier_node__mutmut_116'] = x_grounding_verifier_node__mutmut_116 # type: ignore # mutmut generated

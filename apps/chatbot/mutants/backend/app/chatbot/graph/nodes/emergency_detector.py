import re
import time
from typing import Dict, Any
from backend.app.chatbot.graph.state import ChatbotState

# Critical emergency indicator patterns
EMERGENCY_REGEX_PATTERNS = [
    r"\b(chest\s+pain|chest\s+tightness|tightness\s+in\s+(?:my\s+)?chest|crushing\s+(chest\s+)?pressure|heart\s+attack|angina)\b",
    r"\b(can'?t\s+breathe|cannot\s+breathe|unable\s+to\s+breathe|difficulty\s+breathing|trouble\s+breathing|shortness\s+of\s+breath|short\s+of\s+breath|gasping(\s+for\s+air)?|choking|suffocating)\b",
    r"\b(stroke|facial\s+droop\w*|face(\s+\w+)?\s+droop\w*|arm\s+weakness|sudden\s+numbness|slurr\w*\s+speech|speech(\s+\w+)?\s+slurr\w*|sudden\s+paralysis)\b",
    r"\b(severe\s+bleeding|heavy\s+bleeding|bleeding\s+heavily|uncontrolled\s+(severe\s+)?bleeding|coughing\s+(up\s+)?blood|vomiting\s+blood)\b",
    r"\b(unconscious|unresponsive|passed\s+out|fainted|fainting|blackout|seizure|convulsions)\b",
    r"\b(suicid(e|al)|kill\s+myself|end\s+my\s+life|want\s+to\s+die)\b",
    r"\b(overdose|swallowed\s+poison|ingested\s+bleach|poisoning)\b",
    r"\b(anaphylaxis|throat\s+swelling|severe\s+allergic\s+reaction)\b",
]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_emergency_detector_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_emergency_detector_node__mutmut)
def emergency_detector_node(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_orig(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_1(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = None
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_2(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = None
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_3(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") and state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_4(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get(None) or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_5(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("XXsanitized_queryXX") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_6(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("SANITIZED_QUERY") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_7(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get(None, "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_8(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", None)
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_9(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_10(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", )
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_11(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("XXuser_queryXX", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_12(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("USER_QUERY", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_13(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "XXXX")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_14(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = None

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_15(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.upper()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_16(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = None
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_17(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = True
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_18(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = None

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_19(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = "XXXX"

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_20(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = None
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_21(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(None, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_22(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, None)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_23(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_24(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, )
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_25(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = None
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_26(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = False
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_27(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = None
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_28(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(None)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_29(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(1)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_30(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            return

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_31(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = None

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_32(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category and "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_33(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category and "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_34(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category and "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_35(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "XXsuicidXX" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_36(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "SUICID" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_37(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" not in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_38(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "XXkill myselfXX" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_39(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "KILL MYSELF" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_40(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" not in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_41(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "XXwant to dieXX" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_42(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "WANT TO DIE" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_43(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" not in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_44(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "XXend my lifeXX" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_45(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "END MY LIFE" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_46(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" not in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_47(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = None
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_48(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "XX🚨 **URGENT CRISIS SUPPORT** 🚨\n\nXX"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_49(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **urgent crisis support** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_50(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = None

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_51(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "XX🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\nXX"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_52(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **medical emergency detected** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_53(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "XXis_emergencyXX": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_54(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "IS_EMERGENCY": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_55(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": False,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_56(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "XXemergency_responseXX": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_57(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "EMERGENCY_RESPONSE": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_58(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "XXfinal_answerXX": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_59(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "FINAL_ANSWER": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_60(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "XXinfo_badgeXX": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_61(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "INFO_BADGE": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_62(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "XXverifiedXX",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_63(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "VERIFIED",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_64(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "XXsuggested_actionsXX": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_65(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "SUGGESTED_ACTIONS": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_66(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["XXCall 112 (India Emergency)XX", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_67(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["call 112 (india emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_68(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["CALL 112 (INDIA EMERGENCY)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_69(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "XXCall 102 / 108 AmbulanceXX", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_70(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "call 102 / 108 ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_71(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "CALL 102 / 108 AMBULANCE", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_72(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "XXFind Nearest Emergency RoomXX"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_73(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "find nearest emergency room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_74(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "FIND NEAREST EMERGENCY ROOM"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_75(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "XXlatency_recordsXX": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_76(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "LATENCY_RECORDS": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_77(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get(None, {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_78(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", None), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_79(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get({}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_80(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", ), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_81(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("XXlatency_recordsXX", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_82(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("LATENCY_RECORDS", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_83(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "XXemergency_detectorXX": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_84(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "EMERGENCY_DETECTOR": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_85(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) / 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_86(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() + start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_87(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1001},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_88(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "XXis_emergencyXX": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_89(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "IS_EMERGENCY": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_90(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": True,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_91(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_92(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_93(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get(None, {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_94(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", None), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_95(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get({}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_96(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", ), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_97(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_98(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "emergency_detector": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_99(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "XXemergency_detectorXX": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_100(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "EMERGENCY_DETECTOR": (time.time() - start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_101(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) / 1000},
    }


def x_emergency_detector_node__mutmut_102(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() + start_time) * 1000},
    }


def x_emergency_detector_node__mutmut_103(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 2: Emergency Detector
    Rule-based + high-priority detection of life-threatening symptoms.
    Instantly short-circuits the pipeline to deliver immediate emergency instructions.
    """
    start_time = time.time()
    query = state.get("sanitized_query") or state.get("user_query", "")
    query_lower = query.lower()

    is_emergency = False
    triggered_category = ""

    for pattern in EMERGENCY_REGEX_PATTERNS:
        match = re.search(pattern, query_lower)
        if match:
            is_emergency = True
            triggered_category = match.group(0)
            break

    if is_emergency:
        is_crisis = (
            "suicid" in triggered_category
            or "kill myself" in triggered_category
            or "want to die" in triggered_category
            or "end my life" in triggered_category
        )

        if is_crisis:
            response = (
                "🚨 **URGENT CRISIS SUPPORT** 🚨\n\n"
                "If you or someone you know is struggling or in crisis, help is available right now:\n\n"
                "• **India Emergency Services**: Call **112** immediately (or **14416** Tele-MANAS / **1800-599-0019** Kiran 24/7 Mental Health Helpline)\n"
                "• **US/Canada Crisis Lifeline**: Call or text **988** (or text **HOME** to **741741**)\n"
                "• **Local Emergency**: Call **112** (India/EU) or **911** (US/Canada) immediately.\n\n"
                "You are not alone, and support is available at any time."
            )
        else:
            response = (
                "🚨 **MEDICAL EMERGENCY DETECTED** 🚨\n\n"
                "The symptoms you described may indicate a critical, life-threatening emergency:\n\n"
                "1. **Call Emergency Services Immediately**: Dial **112** (India Primary Emergency) or **102 / 108** (Ambulance in India), or **911** (US/Canada).\n"
                "2. **Seek Immediate Emergency Care**: Proceed directly to the nearest hospital Emergency Room. **Do not attempt to drive yourself.**\n"
                "3. **PulseCare Emergency Pavilion**: If you are near our facility, the Emergency Pavilion is open 24/7/365 for urgent care.\n\n"
                "The AI assistant cannot diagnose or manage emergency conditions. Please seek immediate human medical assistance."
            )

        return {
            "is_emergency": True,
            "emergency_response": response,
            "final_answer": response,
            "info_badge": "verified",
            "suggested_actions": ["Call 112 (India Emergency)", "Call 102 / 108 Ambulance", "Find Nearest Emergency Room"],
            "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1000},
        }

    return {
        "is_emergency": False,
        "latency_records": {**state.get("latency_records", {}), "emergency_detector": (time.time() - start_time) * 1001},
    }

mutants_x_emergency_detector_node__mutmut['_mutmut_orig'] = x_emergency_detector_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_1'] = x_emergency_detector_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_2'] = x_emergency_detector_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_3'] = x_emergency_detector_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_4'] = x_emergency_detector_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_5'] = x_emergency_detector_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_6'] = x_emergency_detector_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_7'] = x_emergency_detector_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_8'] = x_emergency_detector_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_9'] = x_emergency_detector_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_10'] = x_emergency_detector_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_11'] = x_emergency_detector_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_12'] = x_emergency_detector_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_13'] = x_emergency_detector_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_14'] = x_emergency_detector_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_15'] = x_emergency_detector_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_16'] = x_emergency_detector_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_17'] = x_emergency_detector_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_18'] = x_emergency_detector_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_19'] = x_emergency_detector_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_20'] = x_emergency_detector_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_21'] = x_emergency_detector_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_22'] = x_emergency_detector_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_23'] = x_emergency_detector_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_24'] = x_emergency_detector_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_25'] = x_emergency_detector_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_26'] = x_emergency_detector_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_27'] = x_emergency_detector_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_28'] = x_emergency_detector_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_29'] = x_emergency_detector_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_30'] = x_emergency_detector_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_31'] = x_emergency_detector_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_32'] = x_emergency_detector_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_33'] = x_emergency_detector_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_34'] = x_emergency_detector_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_35'] = x_emergency_detector_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_36'] = x_emergency_detector_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_37'] = x_emergency_detector_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_38'] = x_emergency_detector_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_39'] = x_emergency_detector_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_40'] = x_emergency_detector_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_41'] = x_emergency_detector_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_42'] = x_emergency_detector_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_43'] = x_emergency_detector_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_44'] = x_emergency_detector_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_45'] = x_emergency_detector_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_46'] = x_emergency_detector_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_47'] = x_emergency_detector_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_48'] = x_emergency_detector_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_49'] = x_emergency_detector_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_50'] = x_emergency_detector_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_51'] = x_emergency_detector_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_52'] = x_emergency_detector_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_53'] = x_emergency_detector_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_54'] = x_emergency_detector_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_55'] = x_emergency_detector_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_56'] = x_emergency_detector_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_57'] = x_emergency_detector_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_58'] = x_emergency_detector_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_59'] = x_emergency_detector_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_60'] = x_emergency_detector_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_61'] = x_emergency_detector_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_62'] = x_emergency_detector_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_63'] = x_emergency_detector_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_64'] = x_emergency_detector_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_65'] = x_emergency_detector_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_66'] = x_emergency_detector_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_67'] = x_emergency_detector_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_68'] = x_emergency_detector_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_69'] = x_emergency_detector_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_70'] = x_emergency_detector_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_71'] = x_emergency_detector_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_72'] = x_emergency_detector_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_73'] = x_emergency_detector_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_74'] = x_emergency_detector_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_75'] = x_emergency_detector_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_76'] = x_emergency_detector_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_77'] = x_emergency_detector_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_78'] = x_emergency_detector_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_79'] = x_emergency_detector_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_80'] = x_emergency_detector_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_81'] = x_emergency_detector_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_82'] = x_emergency_detector_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_83'] = x_emergency_detector_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_84'] = x_emergency_detector_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_85'] = x_emergency_detector_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_86'] = x_emergency_detector_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_87'] = x_emergency_detector_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_88'] = x_emergency_detector_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_89'] = x_emergency_detector_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_90'] = x_emergency_detector_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_91'] = x_emergency_detector_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_92'] = x_emergency_detector_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_93'] = x_emergency_detector_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_94'] = x_emergency_detector_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_95'] = x_emergency_detector_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_96'] = x_emergency_detector_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_97'] = x_emergency_detector_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_98'] = x_emergency_detector_node__mutmut_98 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_99'] = x_emergency_detector_node__mutmut_99 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_100'] = x_emergency_detector_node__mutmut_100 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_101'] = x_emergency_detector_node__mutmut_101 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_102'] = x_emergency_detector_node__mutmut_102 # type: ignore # mutmut generated
mutants_x_emergency_detector_node__mutmut['x_emergency_detector_node__mutmut_103'] = x_emergency_detector_node__mutmut_103 # type: ignore # mutmut generated

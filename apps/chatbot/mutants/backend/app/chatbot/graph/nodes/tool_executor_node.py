import time
import asyncio
from typing import Dict, Any, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models.user import User
from backend.app.chatbot.graph.state import ChatbotState
from backend.app.chatbot.tools.registry import execute_tool
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_tool_executor_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_tool_executor_node__mutmut)
async def tool_executor_node(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_orig(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_1(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = None
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_2(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = None
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_3(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get(None, [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_4(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", None)
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_5(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get([])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_6(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", )
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_7(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("XXroutesXX", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_8(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("ROUTES", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_9(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = None
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_10(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get(None, {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_11(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", None)
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_12(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get({})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_13(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", )
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_14(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("XXextracted_entitiesXX", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_15(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("EXTRACTED_ENTITIES", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_16(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = None

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_17(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).upper()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_18(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") and state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_19(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") and state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_20(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get(None) or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_21(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("XXstandalone_queryXX") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_22(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("STANDALONE_QUERY") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_23(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get(None) or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_24(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("XXsanitized_queryXX") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_25(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("SANITIZED_QUERY") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_26(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get(None, "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_27(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", None)).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_28(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_29(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", )).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_30(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("XXuser_queryXX", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_31(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("USER_QUERY", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_32(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "XXXX")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_33(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = None

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_34(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "XXpersonal_dataXX" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_35(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "PERSONAL_DATA" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_36(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" not in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_37(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "XXmedicine_infoXX" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_38(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "MEDICINE_INFO" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_39(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" not in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_40(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = None
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_41(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get(None)
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_42(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("XXmedicine_nameXX")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_43(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("MEDICINE_NAME")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_44(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_45(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append(None)

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_46(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "XXtoolXX": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_47(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "TOOL": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_48(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "XXlookup_medicineXX",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_49(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "LOOKUP_MEDICINE",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_50(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "XXargsXX": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_51(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "ARGS": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_52(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"XXnameXX": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_53(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"NAME": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_54(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "XXtriage_handoffXX" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_55(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "TRIAGE_HANDOFF" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_56(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" not in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_57(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = None
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_58(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = None
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_59(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=None,
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_60(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=None,
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_61(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=None,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_62(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=None,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_63(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_64(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_65(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_66(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_67(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["XXtoolXX"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_68(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["TOOL"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_69(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["XXargsXX"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_70(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["ARGS"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_71(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append(None)

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_72(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "XXtoolXX": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_73(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "TOOL": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_74(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["XXtoolXX"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_75(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["TOOL"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_76(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "XXinputXX": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_77(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "INPUT": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_78(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["XXargsXX"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_79(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["ARGS"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_80(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "XXresultXX": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_81(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "RESULT": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_82(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "XXtool_callsXX": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_83(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "TOOL_CALLS": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_84(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "XXtool_resultsXX": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_85(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "TOOL_RESULTS": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_86(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_87(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_88(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get(None, {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_89(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", None), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_90(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get({}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_91(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", ), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_92(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_93(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "tool_executor": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_94(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "XXtool_executorXX": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_95(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "TOOL_EXECUTOR": (time.time() - start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_96(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) / 1000},
    }


async def x_tool_executor_node__mutmut_97(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() + start_time) * 1000},
    }


async def x_tool_executor_node__mutmut_98(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User],
) -> Dict[str, Any]:
    """
    Node 6: Safe Tool Executor
    Determines tool invocations from classified routes and entities,
    then executes tools strictly with parameterized queries and authorization enforcement.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    entities = state.get("extracted_entities", {})
    query = (state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")).lower()

    planned_calls: List[Dict[str, Any]] = []

    # 1. Personal Data Route (My Appointments)
    if "personal_data" in routes:
        planned_calls.append({
            "tool": "get_my_appointments",
            "args": {},
        })

    # Public doctor/service retrieval runs through the configured source registry.
    # Personal records and clinical triage remain on their guarded tool paths.
    # Medicine Info Route
    if "medicine_info" in routes:
        med_name = entities.get("medicine_name")
        if not med_name:
            # Try to grab last word or candidate medicine name
            words = query.split()
            for w in words:
                if len(w) > 4 and w not in ["medicine", "about", "information", "what", "does", "take", "side", "effects"]:
                    med_name = w
                    break
        if med_name:
            planned_calls.append({
                "tool": "lookup_medicine",
                "args": {"name": med_name},
            })

    # 4. Triage Handoff Route
    if "triage_handoff" in routes:
        symptom_text = state.get("standalone_query") or state.get("user_query", "")
        planned_calls.append({
            "tool": "handoff_to_triage",
            "args": {"symptom_text": symptom_text},
        })

    # Execute all scheduled tool calls
    tool_results: List[Dict[str, Any]] = []
    for call in planned_calls:
        res = await execute_tool(
            tool_name=call["tool"],
            tool_args=call["args"],
            db=db,
            current_user=current_user,
        )
        tool_results.append({
            "tool": call["tool"],
            "input": call["args"],
            "result": res,
        })

    return {
        "tool_calls": planned_calls,
        "tool_results": tool_results,
        "latency_records": {**state.get("latency_records", {}), "tool_executor": (time.time() - start_time) * 1001},
    }

mutants_x_tool_executor_node__mutmut['_mutmut_orig'] = x_tool_executor_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_1'] = x_tool_executor_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_2'] = x_tool_executor_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_3'] = x_tool_executor_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_4'] = x_tool_executor_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_5'] = x_tool_executor_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_6'] = x_tool_executor_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_7'] = x_tool_executor_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_8'] = x_tool_executor_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_9'] = x_tool_executor_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_10'] = x_tool_executor_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_11'] = x_tool_executor_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_12'] = x_tool_executor_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_13'] = x_tool_executor_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_14'] = x_tool_executor_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_15'] = x_tool_executor_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_16'] = x_tool_executor_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_17'] = x_tool_executor_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_18'] = x_tool_executor_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_19'] = x_tool_executor_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_20'] = x_tool_executor_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_21'] = x_tool_executor_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_22'] = x_tool_executor_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_23'] = x_tool_executor_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_24'] = x_tool_executor_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_25'] = x_tool_executor_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_26'] = x_tool_executor_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_27'] = x_tool_executor_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_28'] = x_tool_executor_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_29'] = x_tool_executor_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_30'] = x_tool_executor_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_31'] = x_tool_executor_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_32'] = x_tool_executor_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_33'] = x_tool_executor_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_34'] = x_tool_executor_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_35'] = x_tool_executor_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_36'] = x_tool_executor_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_37'] = x_tool_executor_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_38'] = x_tool_executor_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_39'] = x_tool_executor_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_40'] = x_tool_executor_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_41'] = x_tool_executor_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_42'] = x_tool_executor_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_43'] = x_tool_executor_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_44'] = x_tool_executor_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_45'] = x_tool_executor_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_46'] = x_tool_executor_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_47'] = x_tool_executor_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_48'] = x_tool_executor_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_49'] = x_tool_executor_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_50'] = x_tool_executor_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_51'] = x_tool_executor_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_52'] = x_tool_executor_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_53'] = x_tool_executor_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_54'] = x_tool_executor_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_55'] = x_tool_executor_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_56'] = x_tool_executor_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_57'] = x_tool_executor_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_58'] = x_tool_executor_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_59'] = x_tool_executor_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_60'] = x_tool_executor_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_61'] = x_tool_executor_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_62'] = x_tool_executor_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_63'] = x_tool_executor_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_64'] = x_tool_executor_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_65'] = x_tool_executor_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_66'] = x_tool_executor_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_67'] = x_tool_executor_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_68'] = x_tool_executor_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_69'] = x_tool_executor_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_70'] = x_tool_executor_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_71'] = x_tool_executor_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_72'] = x_tool_executor_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_73'] = x_tool_executor_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_74'] = x_tool_executor_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_75'] = x_tool_executor_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_76'] = x_tool_executor_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_77'] = x_tool_executor_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_78'] = x_tool_executor_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_79'] = x_tool_executor_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_80'] = x_tool_executor_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_81'] = x_tool_executor_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_82'] = x_tool_executor_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_83'] = x_tool_executor_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_84'] = x_tool_executor_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_85'] = x_tool_executor_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_86'] = x_tool_executor_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_87'] = x_tool_executor_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_88'] = x_tool_executor_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_89'] = x_tool_executor_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_90'] = x_tool_executor_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_91'] = x_tool_executor_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_92'] = x_tool_executor_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_93'] = x_tool_executor_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_94'] = x_tool_executor_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_95'] = x_tool_executor_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_96'] = x_tool_executor_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_97'] = x_tool_executor_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_tool_executor_node__mutmut['x_tool_executor_node__mutmut_98'] = x_tool_executor_node__mutmut_98 # type: ignore # mutmut generated

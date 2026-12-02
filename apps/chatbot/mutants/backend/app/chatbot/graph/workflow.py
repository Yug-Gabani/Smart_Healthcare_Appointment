import logging
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Dict, Any, Optional
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig
from sqlalchemy.future import select
from backend.app.models.user_memory import UserMemory
from backend.app.models.user import User
from backend.app.chatbot.graph.state import ChatbotState
from backend.app.chatbot.graph.nodes.input_guard import input_guard_node
from backend.app.chatbot.graph.nodes.emergency_detector import emergency_detector_node
from backend.app.chatbot.graph.nodes.query_understanding import query_understanding_node
from backend.app.chatbot.graph.nodes.router import router_node
from backend.app.chatbot.graph.nodes.retriever_node import retriever_node
from backend.app.chatbot.graph.nodes.tool_executor_node import tool_executor_node
from backend.app.chatbot.graph.nodes.document_grader import document_grader_node
from backend.app.chatbot.graph.nodes.answer_generator import answer_generator_node
from backend.app.chatbot.graph.nodes.grounding_verifier import grounding_verifier_node
from backend.app.chatbot.graph.nodes.safety_postprocessor import safety_postprocessor_node

logger = logging.getLogger("pulsecare.chatbot.graph")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_wrapped_input_guard__mutmut: MutantDict = {}  # type: ignore # mutmut generated


# --- Node Wrappers that inject Configurable Runtime Dependencies ---

@_mutmut_mutated(mutants_x_wrapped_input_guard__mutmut)
def wrapped_input_guard(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return input_guard_node(state)


# --- Node Wrappers that inject Configurable Runtime Dependencies ---

def x_wrapped_input_guard__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return input_guard_node(state)


# --- Node Wrappers that inject Configurable Runtime Dependencies ---

def x_wrapped_input_guard__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return input_guard_node(None)

mutants_x_wrapped_input_guard__mutmut['_mutmut_orig'] = x_wrapped_input_guard__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_input_guard__mutmut['x_wrapped_input_guard__mutmut_1'] = x_wrapped_input_guard__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_emergency_detector__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_emergency_detector__mutmut)
def wrapped_emergency_detector(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return emergency_detector_node(state)


def x_wrapped_emergency_detector__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return emergency_detector_node(state)


def x_wrapped_emergency_detector__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return emergency_detector_node(None)

mutants_x_wrapped_emergency_detector__mutmut['_mutmut_orig'] = x_wrapped_emergency_detector__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_emergency_detector__mutmut['x_wrapped_emergency_detector__mutmut_1'] = x_wrapped_emergency_detector__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_query_understanding__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_query_understanding__mutmut)
def wrapped_query_understanding(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return query_understanding_node(state)


def x_wrapped_query_understanding__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return query_understanding_node(state)


def x_wrapped_query_understanding__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return query_understanding_node(None)

mutants_x_wrapped_query_understanding__mutmut['_mutmut_orig'] = x_wrapped_query_understanding__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_query_understanding__mutmut['x_wrapped_query_understanding__mutmut_1'] = x_wrapped_query_understanding__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_router__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_router__mutmut)
async def wrapped_router(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await router_node(state)


async def x_wrapped_router__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await router_node(state)


async def x_wrapped_router__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await router_node(None)

mutants_x_wrapped_router__mutmut['_mutmut_orig'] = x_wrapped_router__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_router__mutmut['x_wrapped_router__mutmut_1'] = x_wrapped_router__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_retriever__mutmut)
async def wrapped_retriever(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = None
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_2(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get(None)
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_3(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get(None, {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_4(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", None).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_5(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get({}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_6(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", ).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_7(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("XXconfigurableXX", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_8(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("CONFIGURABLE", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_9(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("XXdbXX")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_10(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("DB")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_11(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = None
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_12(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get(None)
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_13(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get(None, {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_14(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", None).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_15(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get({}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_16(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", ).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_17(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("XXconfigurableXX", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_18(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("CONFIGURABLE", {}).get("current_user")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_19(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("XXcurrent_userXX")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_20(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("CURRENT_USER")
    return await retriever_node(state, db, current_user)


async def x_wrapped_retriever__mutmut_21(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(None, db, current_user)


async def x_wrapped_retriever__mutmut_22(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, None, current_user)


async def x_wrapped_retriever__mutmut_23(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, None)


async def x_wrapped_retriever__mutmut_24(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(db, current_user)


async def x_wrapped_retriever__mutmut_25(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, current_user)


async def x_wrapped_retriever__mutmut_26(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await retriever_node(state, db, )

mutants_x_wrapped_retriever__mutmut['_mutmut_orig'] = x_wrapped_retriever__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_1'] = x_wrapped_retriever__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_2'] = x_wrapped_retriever__mutmut_2 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_3'] = x_wrapped_retriever__mutmut_3 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_4'] = x_wrapped_retriever__mutmut_4 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_5'] = x_wrapped_retriever__mutmut_5 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_6'] = x_wrapped_retriever__mutmut_6 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_7'] = x_wrapped_retriever__mutmut_7 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_8'] = x_wrapped_retriever__mutmut_8 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_9'] = x_wrapped_retriever__mutmut_9 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_10'] = x_wrapped_retriever__mutmut_10 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_11'] = x_wrapped_retriever__mutmut_11 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_12'] = x_wrapped_retriever__mutmut_12 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_13'] = x_wrapped_retriever__mutmut_13 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_14'] = x_wrapped_retriever__mutmut_14 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_15'] = x_wrapped_retriever__mutmut_15 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_16'] = x_wrapped_retriever__mutmut_16 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_17'] = x_wrapped_retriever__mutmut_17 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_18'] = x_wrapped_retriever__mutmut_18 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_19'] = x_wrapped_retriever__mutmut_19 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_20'] = x_wrapped_retriever__mutmut_20 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_21'] = x_wrapped_retriever__mutmut_21 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_22'] = x_wrapped_retriever__mutmut_22 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_23'] = x_wrapped_retriever__mutmut_23 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_24'] = x_wrapped_retriever__mutmut_24 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_25'] = x_wrapped_retriever__mutmut_25 # type: ignore # mutmut generated
mutants_x_wrapped_retriever__mutmut['x_wrapped_retriever__mutmut_26'] = x_wrapped_retriever__mutmut_26 # type: ignore # mutmut generated
mutants_x_wrapped_document_grader__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_document_grader__mutmut)
def wrapped_document_grader(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return document_grader_node(state)


def x_wrapped_document_grader__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return document_grader_node(state)


def x_wrapped_document_grader__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return document_grader_node(None)

mutants_x_wrapped_document_grader__mutmut['_mutmut_orig'] = x_wrapped_document_grader__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_document_grader__mutmut['x_wrapped_document_grader__mutmut_1'] = x_wrapped_document_grader__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_tool_executor__mutmut)
async def wrapped_tool_executor(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = None
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_2(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get(None)
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_3(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get(None, {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_4(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", None).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_5(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get({}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_6(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", ).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_7(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("XXconfigurableXX", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_8(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("CONFIGURABLE", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_9(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("XXdbXX")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_10(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("DB")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_11(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = None
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_12(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get(None)
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_13(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get(None, {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_14(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", None).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_15(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get({}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_16(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", ).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_17(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("XXconfigurableXX", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_18(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("CONFIGURABLE", {}).get("current_user")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_19(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("XXcurrent_userXX")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_20(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("CURRENT_USER")
    return await tool_executor_node(state, db, current_user)


async def x_wrapped_tool_executor__mutmut_21(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(None, db, current_user)


async def x_wrapped_tool_executor__mutmut_22(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, None, current_user)


async def x_wrapped_tool_executor__mutmut_23(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, None)


async def x_wrapped_tool_executor__mutmut_24(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(db, current_user)


async def x_wrapped_tool_executor__mutmut_25(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, current_user)


async def x_wrapped_tool_executor__mutmut_26(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    db: AsyncSession = config.get("configurable", {}).get("db")
    current_user: Optional[User] = config.get("configurable", {}).get("current_user")
    return await tool_executor_node(state, db, )

mutants_x_wrapped_tool_executor__mutmut['_mutmut_orig'] = x_wrapped_tool_executor__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_1'] = x_wrapped_tool_executor__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_2'] = x_wrapped_tool_executor__mutmut_2 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_3'] = x_wrapped_tool_executor__mutmut_3 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_4'] = x_wrapped_tool_executor__mutmut_4 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_5'] = x_wrapped_tool_executor__mutmut_5 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_6'] = x_wrapped_tool_executor__mutmut_6 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_7'] = x_wrapped_tool_executor__mutmut_7 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_8'] = x_wrapped_tool_executor__mutmut_8 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_9'] = x_wrapped_tool_executor__mutmut_9 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_10'] = x_wrapped_tool_executor__mutmut_10 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_11'] = x_wrapped_tool_executor__mutmut_11 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_12'] = x_wrapped_tool_executor__mutmut_12 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_13'] = x_wrapped_tool_executor__mutmut_13 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_14'] = x_wrapped_tool_executor__mutmut_14 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_15'] = x_wrapped_tool_executor__mutmut_15 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_16'] = x_wrapped_tool_executor__mutmut_16 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_17'] = x_wrapped_tool_executor__mutmut_17 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_18'] = x_wrapped_tool_executor__mutmut_18 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_19'] = x_wrapped_tool_executor__mutmut_19 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_20'] = x_wrapped_tool_executor__mutmut_20 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_21'] = x_wrapped_tool_executor__mutmut_21 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_22'] = x_wrapped_tool_executor__mutmut_22 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_23'] = x_wrapped_tool_executor__mutmut_23 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_24'] = x_wrapped_tool_executor__mutmut_24 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_25'] = x_wrapped_tool_executor__mutmut_25 # type: ignore # mutmut generated
mutants_x_wrapped_tool_executor__mutmut['x_wrapped_tool_executor__mutmut_26'] = x_wrapped_tool_executor__mutmut_26 # type: ignore # mutmut generated
mutants_x_wrapped_answer_generator__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_answer_generator__mutmut)
async def wrapped_answer_generator(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await answer_generator_node(state)


async def x_wrapped_answer_generator__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await answer_generator_node(state)


async def x_wrapped_answer_generator__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return await answer_generator_node(None)

mutants_x_wrapped_answer_generator__mutmut['_mutmut_orig'] = x_wrapped_answer_generator__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_answer_generator__mutmut['x_wrapped_answer_generator__mutmut_1'] = x_wrapped_answer_generator__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_grounding_verifier__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_grounding_verifier__mutmut)
def wrapped_grounding_verifier(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return grounding_verifier_node(state)


def x_wrapped_grounding_verifier__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return grounding_verifier_node(state)


def x_wrapped_grounding_verifier__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return grounding_verifier_node(None)

mutants_x_wrapped_grounding_verifier__mutmut['_mutmut_orig'] = x_wrapped_grounding_verifier__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_grounding_verifier__mutmut['x_wrapped_grounding_verifier__mutmut_1'] = x_wrapped_grounding_verifier__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrapped_safety_postprocessor__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrapped_safety_postprocessor__mutmut)
def wrapped_safety_postprocessor(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return safety_postprocessor_node(state)


def x_wrapped_safety_postprocessor__mutmut_orig(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return safety_postprocessor_node(state)


def x_wrapped_safety_postprocessor__mutmut_1(state: ChatbotState, config: RunnableConfig) -> Dict[str, Any]:
    return safety_postprocessor_node(None)

mutants_x_wrapped_safety_postprocessor__mutmut['_mutmut_orig'] = x_wrapped_safety_postprocessor__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrapped_safety_postprocessor__mutmut['x_wrapped_safety_postprocessor__mutmut_1'] = x_wrapped_safety_postprocessor__mutmut_1 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


# --- Conditional Branching Evaluators ---

@_mutmut_mutated(mutants_x_check_guard_condition__mutmut)
def check_guard_condition(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "safety_postprocessor"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_orig(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "safety_postprocessor"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_1(state: ChatbotState) -> str:
    if state.get(None):
        return "safety_postprocessor"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_2(state: ChatbotState) -> str:
    if state.get("XXguard_triggeredXX"):
        return "safety_postprocessor"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_3(state: ChatbotState) -> str:
    if state.get("GUARD_TRIGGERED"):
        return "safety_postprocessor"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_4(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "XXsafety_postprocessorXX"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_5(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "SAFETY_POSTPROCESSOR"
    return "emergency_detector"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_6(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "safety_postprocessor"
    return "XXemergency_detectorXX"


# --- Conditional Branching Evaluators ---

def x_check_guard_condition__mutmut_7(state: ChatbotState) -> str:
    if state.get("guard_triggered"):
        return "safety_postprocessor"
    return "EMERGENCY_DETECTOR"

mutants_x_check_guard_condition__mutmut['_mutmut_orig'] = x_check_guard_condition__mutmut_orig # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_1'] = x_check_guard_condition__mutmut_1 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_2'] = x_check_guard_condition__mutmut_2 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_3'] = x_check_guard_condition__mutmut_3 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_4'] = x_check_guard_condition__mutmut_4 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_5'] = x_check_guard_condition__mutmut_5 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_6'] = x_check_guard_condition__mutmut_6 # type: ignore # mutmut generated
mutants_x_check_guard_condition__mutmut['x_check_guard_condition__mutmut_7'] = x_check_guard_condition__mutmut_7 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_check_emergency_condition__mutmut)
def check_emergency_condition(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "safety_postprocessor"
    return "query_understanding"


def x_check_emergency_condition__mutmut_orig(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "safety_postprocessor"
    return "query_understanding"


def x_check_emergency_condition__mutmut_1(state: ChatbotState) -> str:
    if state.get(None):
        return "safety_postprocessor"
    return "query_understanding"


def x_check_emergency_condition__mutmut_2(state: ChatbotState) -> str:
    if state.get("XXis_emergencyXX"):
        return "safety_postprocessor"
    return "query_understanding"


def x_check_emergency_condition__mutmut_3(state: ChatbotState) -> str:
    if state.get("IS_EMERGENCY"):
        return "safety_postprocessor"
    return "query_understanding"


def x_check_emergency_condition__mutmut_4(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "XXsafety_postprocessorXX"
    return "query_understanding"


def x_check_emergency_condition__mutmut_5(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "SAFETY_POSTPROCESSOR"
    return "query_understanding"


def x_check_emergency_condition__mutmut_6(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "safety_postprocessor"
    return "XXquery_understandingXX"


def x_check_emergency_condition__mutmut_7(state: ChatbotState) -> str:
    if state.get("is_emergency"):
        return "safety_postprocessor"
    return "QUERY_UNDERSTANDING"

mutants_x_check_emergency_condition__mutmut['_mutmut_orig'] = x_check_emergency_condition__mutmut_orig # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_1'] = x_check_emergency_condition__mutmut_1 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_2'] = x_check_emergency_condition__mutmut_2 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_3'] = x_check_emergency_condition__mutmut_3 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_4'] = x_check_emergency_condition__mutmut_4 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_5'] = x_check_emergency_condition__mutmut_5 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_6'] = x_check_emergency_condition__mutmut_6 # type: ignore # mutmut generated
mutants_x_check_emergency_condition__mutmut['x_check_emergency_condition__mutmut_7'] = x_check_emergency_condition__mutmut_7 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_check_router_condition__mutmut)
def check_router_condition(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_orig(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_1(state: ChatbotState) -> str:
    routes = None
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_2(state: ChatbotState) -> str:
    routes = state.get(None, [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_3(state: ChatbotState) -> str:
    routes = state.get("routes", None)
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_4(state: ChatbotState) -> str:
    routes = state.get([])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_5(state: ChatbotState) -> str:
    routes = state.get("routes", )
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_6(state: ChatbotState) -> str:
    routes = state.get("XXroutesXX", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_7(state: ChatbotState) -> str:
    routes = state.get("ROUTES", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_8(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) or len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_9(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(None) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_10(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r not in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_11(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["XXdirect_llmXX", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_12(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["DIRECT_LLM", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_13(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "XXout_of_scopeXX"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_14(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "OUT_OF_SCOPE"]) and len(routes) == 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_15(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) != 1:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_16(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 2:
        return "answer_generator"
    return "retriever"


def x_check_router_condition__mutmut_17(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "XXanswer_generatorXX"
    return "retriever"


def x_check_router_condition__mutmut_18(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "ANSWER_GENERATOR"
    return "retriever"


def x_check_router_condition__mutmut_19(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "XXretrieverXX"


def x_check_router_condition__mutmut_20(state: ChatbotState) -> str:
    routes = state.get("routes", [])
    if any(r in routes for r in ["direct_llm", "out_of_scope"]) and len(routes) == 1:
        return "answer_generator"
    return "RETRIEVER"

mutants_x_check_router_condition__mutmut['_mutmut_orig'] = x_check_router_condition__mutmut_orig # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_1'] = x_check_router_condition__mutmut_1 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_2'] = x_check_router_condition__mutmut_2 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_3'] = x_check_router_condition__mutmut_3 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_4'] = x_check_router_condition__mutmut_4 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_5'] = x_check_router_condition__mutmut_5 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_6'] = x_check_router_condition__mutmut_6 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_7'] = x_check_router_condition__mutmut_7 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_8'] = x_check_router_condition__mutmut_8 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_9'] = x_check_router_condition__mutmut_9 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_10'] = x_check_router_condition__mutmut_10 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_11'] = x_check_router_condition__mutmut_11 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_12'] = x_check_router_condition__mutmut_12 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_13'] = x_check_router_condition__mutmut_13 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_14'] = x_check_router_condition__mutmut_14 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_15'] = x_check_router_condition__mutmut_15 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_16'] = x_check_router_condition__mutmut_16 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_17'] = x_check_router_condition__mutmut_17 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_18'] = x_check_router_condition__mutmut_18 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_19'] = x_check_router_condition__mutmut_19 # type: ignore # mutmut generated
mutants_x_check_router_condition__mutmut['x_check_router_condition__mutmut_20'] = x_check_router_condition__mutmut_20 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_check_grader_condition__mutmut)
def check_grader_condition(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_orig(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_1(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) or state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_2(state: ChatbotState) -> str:
    if state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_3(state: ChatbotState) -> str:
    if not state.get(None, True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_4(state: ChatbotState) -> str:
    if not state.get("documents_relevant", None) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_5(state: ChatbotState) -> str:
    if not state.get(True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_6(state: ChatbotState) -> str:
    if not state.get("documents_relevant", ) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_7(state: ChatbotState) -> str:
    if not state.get("XXdocuments_relevantXX", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_8(state: ChatbotState) -> str:
    if not state.get("DOCUMENTS_RELEVANT", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_9(state: ChatbotState) -> str:
    if not state.get("documents_relevant", False) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_10(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get(None, 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_11(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", None) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_12(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get(0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_13(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", ) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_14(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("XXretrieval_retry_countXX", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_15(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("RETRIEVAL_RETRY_COUNT", 0) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_16(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 1) <= 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_17(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) < 2:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_18(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 3:
        return "retriever"
    return "tool_executor"


def x_check_grader_condition__mutmut_19(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "XXretrieverXX"
    return "tool_executor"


def x_check_grader_condition__mutmut_20(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "RETRIEVER"
    return "tool_executor"


def x_check_grader_condition__mutmut_21(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "XXtool_executorXX"


def x_check_grader_condition__mutmut_22(state: ChatbotState) -> str:
    if not state.get("documents_relevant", True) and state.get("retrieval_retry_count", 0) <= 2:
        return "retriever"
    return "TOOL_EXECUTOR"

mutants_x_check_grader_condition__mutmut['_mutmut_orig'] = x_check_grader_condition__mutmut_orig # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_1'] = x_check_grader_condition__mutmut_1 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_2'] = x_check_grader_condition__mutmut_2 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_3'] = x_check_grader_condition__mutmut_3 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_4'] = x_check_grader_condition__mutmut_4 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_5'] = x_check_grader_condition__mutmut_5 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_6'] = x_check_grader_condition__mutmut_6 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_7'] = x_check_grader_condition__mutmut_7 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_8'] = x_check_grader_condition__mutmut_8 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_9'] = x_check_grader_condition__mutmut_9 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_10'] = x_check_grader_condition__mutmut_10 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_11'] = x_check_grader_condition__mutmut_11 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_12'] = x_check_grader_condition__mutmut_12 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_13'] = x_check_grader_condition__mutmut_13 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_14'] = x_check_grader_condition__mutmut_14 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_15'] = x_check_grader_condition__mutmut_15 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_16'] = x_check_grader_condition__mutmut_16 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_17'] = x_check_grader_condition__mutmut_17 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_18'] = x_check_grader_condition__mutmut_18 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_19'] = x_check_grader_condition__mutmut_19 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_20'] = x_check_grader_condition__mutmut_20 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_21'] = x_check_grader_condition__mutmut_21 # type: ignore # mutmut generated
mutants_x_check_grader_condition__mutmut['x_check_grader_condition__mutmut_22'] = x_check_grader_condition__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_chatbot_graph__mutmut)
def build_chatbot_graph() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_orig() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_1() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = None

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_2() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(None)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_3() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node(None, wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_4() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", None)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_5() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node(wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_6() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", )
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_7() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("XXinput_guardXX", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_8() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("INPUT_GUARD", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_9() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node(None, wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_10() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", None)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_11() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node(wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_12() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", )
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_13() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("XXemergency_detectorXX", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_14() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("EMERGENCY_DETECTOR", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_15() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node(None, wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_16() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", None)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_17() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node(wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_18() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", )
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_19() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("XXquery_understandingXX", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_20() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("QUERY_UNDERSTANDING", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_21() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node(None, wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_22() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", None)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_23() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node(wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_24() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", )
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_25() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("XXrouterXX", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_26() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("ROUTER", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_27() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node(None, wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_28() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", None)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_29() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node(wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_30() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", )
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_31() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("XXretrieverXX", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_32() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("RETRIEVER", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_33() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node(None, wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_34() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", None)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_35() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node(wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_36() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", )
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_37() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("XXdocument_graderXX", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_38() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("DOCUMENT_GRADER", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_39() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node(None, wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_40() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", None)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_41() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node(wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_42() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", )
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_43() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("XXtool_executorXX", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_44() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("TOOL_EXECUTOR", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_45() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node(None, wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_46() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", None)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_47() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node(wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_48() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", )
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_49() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("XXanswer_generatorXX", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_50() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("ANSWER_GENERATOR", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_51() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node(None, wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_52() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", None)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_53() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node(wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_54() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", )
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_55() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("XXgrounding_verifierXX", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_56() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("GROUNDING_VERIFIER", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_57() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node(None, wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_58() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", None)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_59() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node(wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_60() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", )

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_61() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("XXsafety_postprocessorXX", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_62() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("SAFETY_POSTPROCESSOR", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_63() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(None, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_64() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, None)

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_65() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge("input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_66() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, )

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_67() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "XXinput_guardXX")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_68() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "INPUT_GUARD")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_69() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        None,
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_70() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        None,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_71() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        None,
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_72() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_73() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_74() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_75() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "XXinput_guardXX",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_76() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "INPUT_GUARD",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_77() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "XXsafety_postprocessorXX": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_78() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "SAFETY_POSTPROCESSOR": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_79() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "XXsafety_postprocessorXX",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_80() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "SAFETY_POSTPROCESSOR",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_81() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "XXemergency_detectorXX": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_82() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "EMERGENCY_DETECTOR": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_83() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "XXemergency_detectorXX",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_84() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "EMERGENCY_DETECTOR",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_85() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        None,
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_86() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        None,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_87() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        None,
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_88() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_89() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_90() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_91() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "XXemergency_detectorXX",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_92() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "EMERGENCY_DETECTOR",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_93() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "XXsafety_postprocessorXX": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_94() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "SAFETY_POSTPROCESSOR": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_95() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "XXsafety_postprocessorXX",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_96() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "SAFETY_POSTPROCESSOR",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_97() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "XXquery_understandingXX": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_98() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "QUERY_UNDERSTANDING": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_99() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "XXquery_understandingXX",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_100() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "QUERY_UNDERSTANDING",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_101() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge(None, "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_102() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", None)

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_103() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_104() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", )

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_105() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("XXquery_understandingXX", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_106() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("QUERY_UNDERSTANDING", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_107() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "XXrouterXX")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_108() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "ROUTER")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_109() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        None,
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_110() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        None,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_111() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        None,
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_112() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_113() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_114() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_115() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "XXrouterXX",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_116() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "ROUTER",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_117() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "XXanswer_generatorXX": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_118() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "ANSWER_GENERATOR": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_119() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "XXanswer_generatorXX",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_120() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "ANSWER_GENERATOR",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_121() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "XXretrieverXX": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_122() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "RETRIEVER": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_123() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "XXretrieverXX",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_124() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "RETRIEVER",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_125() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge(None, "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_126() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", None)

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_127() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_128() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", )

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_129() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("XXretrieverXX", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_130() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("RETRIEVER", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_131() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "XXdocument_graderXX")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_132() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "DOCUMENT_GRADER")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_133() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        None,
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_134() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        None,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_135() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        None,
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_136() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_137() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_138() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_139() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "XXdocument_graderXX",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_140() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "DOCUMENT_GRADER",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_141() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "XXretrieverXX": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_142() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "RETRIEVER": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_143() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "XXretrieverXX",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_144() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "RETRIEVER",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_145() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "XXtool_executorXX": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_146() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "TOOL_EXECUTOR": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_147() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "XXtool_executorXX",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_148() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "TOOL_EXECUTOR",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_149() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge(None, "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_150() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", None)

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_151() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_152() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", )

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_153() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("XXtool_executorXX", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_154() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("TOOL_EXECUTOR", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_155() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "XXanswer_generatorXX")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_156() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "ANSWER_GENERATOR")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_157() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge(None, "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_158() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", None)

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_159() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_160() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", )

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_161() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("XXanswer_generatorXX", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_162() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("ANSWER_GENERATOR", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_163() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "XXgrounding_verifierXX")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_164() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "GROUNDING_VERIFIER")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_165() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge(None, "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_166() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", None)

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_167() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_168() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", )

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_169() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("XXgrounding_verifierXX", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_170() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("GROUNDING_VERIFIER", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_171() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "XXsafety_postprocessorXX")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_172() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "SAFETY_POSTPROCESSOR")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_173() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge(None, END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_174() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", None)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_175() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge(END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_176() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", )

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_177() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("XXsafety_postprocessorXX", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_178() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("SAFETY_POSTPROCESSOR", END)

    compiled = workflow.compile()
    return compiled


def x_build_chatbot_graph__mutmut_179() -> Any:
    """
    Constructs and compiles the 10-node LangGraph StateMachine:
    1. input_guard
    2. emergency_detector
    3. query_understanding
    4. router
    5. retriever
    6. document_grader
    7. tool_executor
    8. answer_generator
    9. grounding_verifier
    10. safety_postprocessor
    """
    workflow = StateGraph(ChatbotState)

    # Add Nodes
    workflow.add_node("input_guard", wrapped_input_guard)
    workflow.add_node("emergency_detector", wrapped_emergency_detector)
    workflow.add_node("query_understanding", wrapped_query_understanding)
    workflow.add_node("router", wrapped_router)
    workflow.add_node("retriever", wrapped_retriever)
    workflow.add_node("document_grader", wrapped_document_grader)
    workflow.add_node("tool_executor", wrapped_tool_executor)
    workflow.add_node("answer_generator", wrapped_answer_generator)
    workflow.add_node("grounding_verifier", wrapped_grounding_verifier)
    workflow.add_node("safety_postprocessor", wrapped_safety_postprocessor)

    # Edge: START -> input_guard
    workflow.add_edge(START, "input_guard")

    # Conditional: input_guard
    workflow.add_conditional_edges(
        "input_guard",
        check_guard_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "emergency_detector": "emergency_detector",
        },
    )

    # Conditional: emergency_detector
    workflow.add_conditional_edges(
        "emergency_detector",
        check_emergency_condition,
        {
            "safety_postprocessor": "safety_postprocessor",
            "query_understanding": "query_understanding",
        },
    )

    # Edge: query_understanding -> router
    workflow.add_edge("query_understanding", "router")

    # Conditional: router
    workflow.add_conditional_edges(
        "router",
        check_router_condition,
        {
            "answer_generator": "answer_generator",
            "retriever": "retriever",
        },
    )

    # Edge: retriever -> document_grader
    workflow.add_edge("retriever", "document_grader")

    # Conditional: document_grader (CRAG loop)
    workflow.add_conditional_edges(
        "document_grader",
        check_grader_condition,
        {
            "retriever": "retriever",
            "tool_executor": "tool_executor",
        },
    )

    # Edge: tool_executor -> answer_generator
    workflow.add_edge("tool_executor", "answer_generator")

    # Edge: answer_generator -> grounding_verifier
    workflow.add_edge("answer_generator", "grounding_verifier")

    # Edge: grounding_verifier -> safety_postprocessor
    workflow.add_edge("grounding_verifier", "safety_postprocessor")

    # Edge: safety_postprocessor -> END
    workflow.add_edge("safety_postprocessor", END)

    compiled = None
    return compiled

mutants_x_build_chatbot_graph__mutmut['_mutmut_orig'] = x_build_chatbot_graph__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_1'] = x_build_chatbot_graph__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_2'] = x_build_chatbot_graph__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_3'] = x_build_chatbot_graph__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_4'] = x_build_chatbot_graph__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_5'] = x_build_chatbot_graph__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_6'] = x_build_chatbot_graph__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_7'] = x_build_chatbot_graph__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_8'] = x_build_chatbot_graph__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_9'] = x_build_chatbot_graph__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_10'] = x_build_chatbot_graph__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_11'] = x_build_chatbot_graph__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_12'] = x_build_chatbot_graph__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_13'] = x_build_chatbot_graph__mutmut_13 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_14'] = x_build_chatbot_graph__mutmut_14 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_15'] = x_build_chatbot_graph__mutmut_15 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_16'] = x_build_chatbot_graph__mutmut_16 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_17'] = x_build_chatbot_graph__mutmut_17 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_18'] = x_build_chatbot_graph__mutmut_18 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_19'] = x_build_chatbot_graph__mutmut_19 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_20'] = x_build_chatbot_graph__mutmut_20 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_21'] = x_build_chatbot_graph__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_22'] = x_build_chatbot_graph__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_23'] = x_build_chatbot_graph__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_24'] = x_build_chatbot_graph__mutmut_24 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_25'] = x_build_chatbot_graph__mutmut_25 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_26'] = x_build_chatbot_graph__mutmut_26 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_27'] = x_build_chatbot_graph__mutmut_27 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_28'] = x_build_chatbot_graph__mutmut_28 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_29'] = x_build_chatbot_graph__mutmut_29 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_30'] = x_build_chatbot_graph__mutmut_30 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_31'] = x_build_chatbot_graph__mutmut_31 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_32'] = x_build_chatbot_graph__mutmut_32 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_33'] = x_build_chatbot_graph__mutmut_33 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_34'] = x_build_chatbot_graph__mutmut_34 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_35'] = x_build_chatbot_graph__mutmut_35 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_36'] = x_build_chatbot_graph__mutmut_36 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_37'] = x_build_chatbot_graph__mutmut_37 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_38'] = x_build_chatbot_graph__mutmut_38 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_39'] = x_build_chatbot_graph__mutmut_39 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_40'] = x_build_chatbot_graph__mutmut_40 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_41'] = x_build_chatbot_graph__mutmut_41 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_42'] = x_build_chatbot_graph__mutmut_42 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_43'] = x_build_chatbot_graph__mutmut_43 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_44'] = x_build_chatbot_graph__mutmut_44 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_45'] = x_build_chatbot_graph__mutmut_45 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_46'] = x_build_chatbot_graph__mutmut_46 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_47'] = x_build_chatbot_graph__mutmut_47 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_48'] = x_build_chatbot_graph__mutmut_48 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_49'] = x_build_chatbot_graph__mutmut_49 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_50'] = x_build_chatbot_graph__mutmut_50 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_51'] = x_build_chatbot_graph__mutmut_51 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_52'] = x_build_chatbot_graph__mutmut_52 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_53'] = x_build_chatbot_graph__mutmut_53 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_54'] = x_build_chatbot_graph__mutmut_54 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_55'] = x_build_chatbot_graph__mutmut_55 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_56'] = x_build_chatbot_graph__mutmut_56 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_57'] = x_build_chatbot_graph__mutmut_57 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_58'] = x_build_chatbot_graph__mutmut_58 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_59'] = x_build_chatbot_graph__mutmut_59 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_60'] = x_build_chatbot_graph__mutmut_60 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_61'] = x_build_chatbot_graph__mutmut_61 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_62'] = x_build_chatbot_graph__mutmut_62 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_63'] = x_build_chatbot_graph__mutmut_63 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_64'] = x_build_chatbot_graph__mutmut_64 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_65'] = x_build_chatbot_graph__mutmut_65 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_66'] = x_build_chatbot_graph__mutmut_66 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_67'] = x_build_chatbot_graph__mutmut_67 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_68'] = x_build_chatbot_graph__mutmut_68 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_69'] = x_build_chatbot_graph__mutmut_69 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_70'] = x_build_chatbot_graph__mutmut_70 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_71'] = x_build_chatbot_graph__mutmut_71 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_72'] = x_build_chatbot_graph__mutmut_72 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_73'] = x_build_chatbot_graph__mutmut_73 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_74'] = x_build_chatbot_graph__mutmut_74 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_75'] = x_build_chatbot_graph__mutmut_75 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_76'] = x_build_chatbot_graph__mutmut_76 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_77'] = x_build_chatbot_graph__mutmut_77 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_78'] = x_build_chatbot_graph__mutmut_78 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_79'] = x_build_chatbot_graph__mutmut_79 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_80'] = x_build_chatbot_graph__mutmut_80 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_81'] = x_build_chatbot_graph__mutmut_81 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_82'] = x_build_chatbot_graph__mutmut_82 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_83'] = x_build_chatbot_graph__mutmut_83 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_84'] = x_build_chatbot_graph__mutmut_84 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_85'] = x_build_chatbot_graph__mutmut_85 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_86'] = x_build_chatbot_graph__mutmut_86 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_87'] = x_build_chatbot_graph__mutmut_87 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_88'] = x_build_chatbot_graph__mutmut_88 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_89'] = x_build_chatbot_graph__mutmut_89 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_90'] = x_build_chatbot_graph__mutmut_90 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_91'] = x_build_chatbot_graph__mutmut_91 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_92'] = x_build_chatbot_graph__mutmut_92 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_93'] = x_build_chatbot_graph__mutmut_93 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_94'] = x_build_chatbot_graph__mutmut_94 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_95'] = x_build_chatbot_graph__mutmut_95 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_96'] = x_build_chatbot_graph__mutmut_96 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_97'] = x_build_chatbot_graph__mutmut_97 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_98'] = x_build_chatbot_graph__mutmut_98 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_99'] = x_build_chatbot_graph__mutmut_99 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_100'] = x_build_chatbot_graph__mutmut_100 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_101'] = x_build_chatbot_graph__mutmut_101 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_102'] = x_build_chatbot_graph__mutmut_102 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_103'] = x_build_chatbot_graph__mutmut_103 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_104'] = x_build_chatbot_graph__mutmut_104 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_105'] = x_build_chatbot_graph__mutmut_105 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_106'] = x_build_chatbot_graph__mutmut_106 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_107'] = x_build_chatbot_graph__mutmut_107 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_108'] = x_build_chatbot_graph__mutmut_108 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_109'] = x_build_chatbot_graph__mutmut_109 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_110'] = x_build_chatbot_graph__mutmut_110 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_111'] = x_build_chatbot_graph__mutmut_111 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_112'] = x_build_chatbot_graph__mutmut_112 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_113'] = x_build_chatbot_graph__mutmut_113 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_114'] = x_build_chatbot_graph__mutmut_114 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_115'] = x_build_chatbot_graph__mutmut_115 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_116'] = x_build_chatbot_graph__mutmut_116 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_117'] = x_build_chatbot_graph__mutmut_117 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_118'] = x_build_chatbot_graph__mutmut_118 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_119'] = x_build_chatbot_graph__mutmut_119 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_120'] = x_build_chatbot_graph__mutmut_120 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_121'] = x_build_chatbot_graph__mutmut_121 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_122'] = x_build_chatbot_graph__mutmut_122 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_123'] = x_build_chatbot_graph__mutmut_123 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_124'] = x_build_chatbot_graph__mutmut_124 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_125'] = x_build_chatbot_graph__mutmut_125 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_126'] = x_build_chatbot_graph__mutmut_126 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_127'] = x_build_chatbot_graph__mutmut_127 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_128'] = x_build_chatbot_graph__mutmut_128 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_129'] = x_build_chatbot_graph__mutmut_129 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_130'] = x_build_chatbot_graph__mutmut_130 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_131'] = x_build_chatbot_graph__mutmut_131 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_132'] = x_build_chatbot_graph__mutmut_132 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_133'] = x_build_chatbot_graph__mutmut_133 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_134'] = x_build_chatbot_graph__mutmut_134 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_135'] = x_build_chatbot_graph__mutmut_135 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_136'] = x_build_chatbot_graph__mutmut_136 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_137'] = x_build_chatbot_graph__mutmut_137 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_138'] = x_build_chatbot_graph__mutmut_138 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_139'] = x_build_chatbot_graph__mutmut_139 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_140'] = x_build_chatbot_graph__mutmut_140 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_141'] = x_build_chatbot_graph__mutmut_141 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_142'] = x_build_chatbot_graph__mutmut_142 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_143'] = x_build_chatbot_graph__mutmut_143 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_144'] = x_build_chatbot_graph__mutmut_144 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_145'] = x_build_chatbot_graph__mutmut_145 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_146'] = x_build_chatbot_graph__mutmut_146 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_147'] = x_build_chatbot_graph__mutmut_147 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_148'] = x_build_chatbot_graph__mutmut_148 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_149'] = x_build_chatbot_graph__mutmut_149 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_150'] = x_build_chatbot_graph__mutmut_150 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_151'] = x_build_chatbot_graph__mutmut_151 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_152'] = x_build_chatbot_graph__mutmut_152 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_153'] = x_build_chatbot_graph__mutmut_153 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_154'] = x_build_chatbot_graph__mutmut_154 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_155'] = x_build_chatbot_graph__mutmut_155 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_156'] = x_build_chatbot_graph__mutmut_156 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_157'] = x_build_chatbot_graph__mutmut_157 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_158'] = x_build_chatbot_graph__mutmut_158 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_159'] = x_build_chatbot_graph__mutmut_159 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_160'] = x_build_chatbot_graph__mutmut_160 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_161'] = x_build_chatbot_graph__mutmut_161 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_162'] = x_build_chatbot_graph__mutmut_162 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_163'] = x_build_chatbot_graph__mutmut_163 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_164'] = x_build_chatbot_graph__mutmut_164 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_165'] = x_build_chatbot_graph__mutmut_165 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_166'] = x_build_chatbot_graph__mutmut_166 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_167'] = x_build_chatbot_graph__mutmut_167 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_168'] = x_build_chatbot_graph__mutmut_168 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_169'] = x_build_chatbot_graph__mutmut_169 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_170'] = x_build_chatbot_graph__mutmut_170 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_171'] = x_build_chatbot_graph__mutmut_171 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_172'] = x_build_chatbot_graph__mutmut_172 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_173'] = x_build_chatbot_graph__mutmut_173 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_174'] = x_build_chatbot_graph__mutmut_174 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_175'] = x_build_chatbot_graph__mutmut_175 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_176'] = x_build_chatbot_graph__mutmut_176 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_177'] = x_build_chatbot_graph__mutmut_177 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_178'] = x_build_chatbot_graph__mutmut_178 # type: ignore # mutmut generated
mutants_x_build_chatbot_graph__mutmut['x_build_chatbot_graph__mutmut_179'] = x_build_chatbot_graph__mutmut_179 # type: ignore # mutmut generated


# Pre-compiled singleton graph instance
chatbot_app = build_chatbot_graph()
mutants_x_run_chatbot_workflow__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run_chatbot_workflow__mutmut)
async def run_chatbot_workflow(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_orig(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_1(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = None
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_2(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if (current_user) and False else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_3(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if (current_user) or True else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_4(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "XXguestXX"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_5(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "GUEST"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_6(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_7(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if (current_user) and False else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_8(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if (current_user) or True else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_9(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = None
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_10(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user or getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_11(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(None, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_12(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, None, True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_13(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", None):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_14(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr("enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_15(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_16(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", ):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_17(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "XXenable_memoryXX", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_18(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "ENABLE_MEMORY", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_19(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", False):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_20(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = None
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_21(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            None
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_22(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(None)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_23(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(None).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_24(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id != current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_25(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = None
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_26(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = None

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_27(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"XXkeyXX": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_28(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"KEY": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_29(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "XXvalueXX": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_30(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "VALUE": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_31(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = None
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_32(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "XXuser_queryXX": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_33(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "USER_QUERY": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_34(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "XXsession_idXX": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_35(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "SESSION_ID": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_36(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "XXuser_idXX": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_37(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "USER_ID": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_38(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "XXuser_roleXX": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_39(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "USER_ROLE": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_40(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "XXhistoryXX": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_41(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "HISTORY": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_42(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history and [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_43(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "XXretrieval_retry_countXX": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_44(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "RETRIEVAL_RETRY_COUNT": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_45(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 1,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_46(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "XXlatency_recordsXX": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_47(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "LATENCY_RECORDS": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_48(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "XXerrorsXX": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_49(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "ERRORS": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_50(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "XXuser_memoriesXX": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_51(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "USER_MEMORIES": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_52(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = None
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_53(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "XXconfigurableXX": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_54(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "CONFIGURABLE": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_55(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "XXdbXX": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_56(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "DB": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_57(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "XXcurrent_userXX": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_58(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "CURRENT_USER": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_59(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = None
    return final_state


async def x_run_chatbot_workflow__mutmut_60(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(None, config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_61(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, config=None)
    return final_state


async def x_run_chatbot_workflow__mutmut_62(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(config=config)
    return final_state


async def x_run_chatbot_workflow__mutmut_63(
    user_query: str,
    session_id: str,
    db: AsyncSession,
    current_user: Optional[User] = None,
    history: Optional[list] = None,
) -> Dict[str, Any]:
    """
    Executes the full LangGraph state machine.
    """
    role = current_user.role.value if current_user else "guest"
    user_id = current_user.id if current_user else None
    # Load long‑term memories if enabled
    user_memories = []
    if current_user and getattr(current_user, "enable_memory", True):
        result = await db.execute(
            select(UserMemory).where(UserMemory.user_id == current_user.id)
        )
        mems = result.scalars().all()
        user_memories = [{"key": m.key, "value": m.value} for m in mems]

    initial_state: ChatbotState = {
        "user_query": user_query,
        "session_id": session_id,
        "user_id": user_id,
        "user_role": role,
        "history": history or [],
        "retrieval_retry_count": 0,
        "latency_records": {},
        "errors": [],
        "user_memories": user_memories,
    }
    
    config: RunnableConfig = {
        "configurable": {
            "db": db,
            "current_user": current_user,
        }
    }
    
    final_state = await chatbot_app.ainvoke(initial_state, )
    return final_state

mutants_x_run_chatbot_workflow__mutmut['_mutmut_orig'] = x_run_chatbot_workflow__mutmut_orig # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_1'] = x_run_chatbot_workflow__mutmut_1 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_2'] = x_run_chatbot_workflow__mutmut_2 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_3'] = x_run_chatbot_workflow__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_4'] = x_run_chatbot_workflow__mutmut_4 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_5'] = x_run_chatbot_workflow__mutmut_5 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_6'] = x_run_chatbot_workflow__mutmut_6 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_7'] = x_run_chatbot_workflow__mutmut_7 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_8'] = x_run_chatbot_workflow__mutmut_8 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_9'] = x_run_chatbot_workflow__mutmut_9 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_10'] = x_run_chatbot_workflow__mutmut_10 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_11'] = x_run_chatbot_workflow__mutmut_11 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_12'] = x_run_chatbot_workflow__mutmut_12 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_13'] = x_run_chatbot_workflow__mutmut_13 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_14'] = x_run_chatbot_workflow__mutmut_14 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_15'] = x_run_chatbot_workflow__mutmut_15 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_16'] = x_run_chatbot_workflow__mutmut_16 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_17'] = x_run_chatbot_workflow__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_18'] = x_run_chatbot_workflow__mutmut_18 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_19'] = x_run_chatbot_workflow__mutmut_19 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_20'] = x_run_chatbot_workflow__mutmut_20 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_21'] = x_run_chatbot_workflow__mutmut_21 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_22'] = x_run_chatbot_workflow__mutmut_22 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_23'] = x_run_chatbot_workflow__mutmut_23 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_24'] = x_run_chatbot_workflow__mutmut_24 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_25'] = x_run_chatbot_workflow__mutmut_25 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_26'] = x_run_chatbot_workflow__mutmut_26 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_27'] = x_run_chatbot_workflow__mutmut_27 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_28'] = x_run_chatbot_workflow__mutmut_28 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_29'] = x_run_chatbot_workflow__mutmut_29 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_30'] = x_run_chatbot_workflow__mutmut_30 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_31'] = x_run_chatbot_workflow__mutmut_31 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_32'] = x_run_chatbot_workflow__mutmut_32 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_33'] = x_run_chatbot_workflow__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_34'] = x_run_chatbot_workflow__mutmut_34 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_35'] = x_run_chatbot_workflow__mutmut_35 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_36'] = x_run_chatbot_workflow__mutmut_36 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_37'] = x_run_chatbot_workflow__mutmut_37 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_38'] = x_run_chatbot_workflow__mutmut_38 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_39'] = x_run_chatbot_workflow__mutmut_39 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_40'] = x_run_chatbot_workflow__mutmut_40 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_41'] = x_run_chatbot_workflow__mutmut_41 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_42'] = x_run_chatbot_workflow__mutmut_42 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_43'] = x_run_chatbot_workflow__mutmut_43 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_44'] = x_run_chatbot_workflow__mutmut_44 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_45'] = x_run_chatbot_workflow__mutmut_45 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_46'] = x_run_chatbot_workflow__mutmut_46 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_47'] = x_run_chatbot_workflow__mutmut_47 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_48'] = x_run_chatbot_workflow__mutmut_48 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_49'] = x_run_chatbot_workflow__mutmut_49 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_50'] = x_run_chatbot_workflow__mutmut_50 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_51'] = x_run_chatbot_workflow__mutmut_51 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_52'] = x_run_chatbot_workflow__mutmut_52 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_53'] = x_run_chatbot_workflow__mutmut_53 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_54'] = x_run_chatbot_workflow__mutmut_54 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_55'] = x_run_chatbot_workflow__mutmut_55 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_56'] = x_run_chatbot_workflow__mutmut_56 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_57'] = x_run_chatbot_workflow__mutmut_57 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_58'] = x_run_chatbot_workflow__mutmut_58 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_59'] = x_run_chatbot_workflow__mutmut_59 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_60'] = x_run_chatbot_workflow__mutmut_60 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_61'] = x_run_chatbot_workflow__mutmut_61 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_62'] = x_run_chatbot_workflow__mutmut_62 # type: ignore # mutmut generated
mutants_x_run_chatbot_workflow__mutmut['x_run_chatbot_workflow__mutmut_63'] = x_run_chatbot_workflow__mutmut_63 # type: ignore # mutmut generated

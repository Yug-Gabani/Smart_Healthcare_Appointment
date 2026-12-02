import time
from typing import Any, Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.core.config import settings
from backend.app.models.user import User
from backend.app.chatbot.graph.state import ChatbotState
from backend.app.chatbot.sources.contracts import SourceRequest
from backend.app.chatbot.sources.registry import build_source_registry

source_registry = build_source_registry(settings)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_retriever_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_retriever_node__mutmut)
async def retriever_node(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_orig(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_1(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = None
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_2(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = None
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_3(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get(None, [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_4(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", None)
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_5(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get([])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_6(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", )
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_7(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("XXroutesXX", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_8(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("ROUTES", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_9(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = None
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_10(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") and state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_11(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") and state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_12(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get(None) or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_13(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("XXstandalone_queryXX") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_14(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("STANDALONE_QUERY") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_15(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get(None) or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_16(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("XXsanitized_queryXX") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_17(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("SANITIZED_QUERY") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_18(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get(None, "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_19(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", None)
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_20(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_21(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", )
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_22(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("XXuser_queryXX", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_23(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("USER_QUERY", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_24(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "XXXX")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_25(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = None

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_26(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get(None)

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_27(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("XXuser_idXX")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_28(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("USER_ID")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_29(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = None
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_30(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(None)
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_31(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r not in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_32(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_33(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = None
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_34(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(None)
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_35(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=None,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_36(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=None,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_37(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=None,
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_38(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=None,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_39(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=None,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_40(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=None,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_41(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=None,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_42(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_43(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_44(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_45(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_46(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_47(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_48(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_49(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get(None, {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_50(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", None),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_51(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get({}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_52(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", ),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_53(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("XXextracted_entitiesXX", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_54(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("EXTRACTED_ENTITIES", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_55(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = None
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_56(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "XXretrieved_docsXX": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_57(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "RETRIEVED_DOCS": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_58(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "XXsource_failuresXX": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_59(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "SOURCE_FAILURES": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_60(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "XXretrieval_retry_countXX": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_61(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "RETRIEVAL_RETRY_COUNT": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_62(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get(None, 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_63(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", None),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_64(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get(0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_65(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", ),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_66(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("XXretrieval_retry_countXX", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_67(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("RETRIEVAL_RETRY_COUNT", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_68(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 1),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_69(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_70(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_71(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get(None, {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_72(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", None), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_73(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get({}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_74(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", ), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_75(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_76(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "retriever": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_77(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "XXretrieverXX": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_78(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "RETRIEVER": (time.time() - start_time) * 1000},
    }


async def x_retriever_node__mutmut_79(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) / 1000},
    }


async def x_retriever_node__mutmut_80(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() + start_time) * 1000},
    }


async def x_retriever_node__mutmut_81(
    state: ChatbotState,
    db: AsyncSession,
    current_user: Optional[User] = None,
) -> Dict[str, Any]:
    """
    Node 5: Configured Knowledge Source Retrieval
    Queries configured knowledge sources through the shared source contract.
    """
    start_time = time.time()
    routes = state.get("routes", [])
    query = state.get("standalone_query") or state.get("sanitized_query") or state.get("user_query", "")
    user_id = state.get("user_id")

    needs_retrieval = any(r in routes for r in [
        "website_help", "health_general", "medicine_info", "doctor_service_lookup",
    ])
    if not needs_retrieval:
        return {
            "retrieved_docs": [],
            "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1000},
        }

    result = await source_registry.retrieve(SourceRequest(
        query=query,
        routes=routes,
        entities=state.get("extracted_entities", {}),
        db=db,
        current_user=current_user,
        user_id=user_id,
        limit=settings.RAG_TOP_K_RERANK,
    ))
    doc_dicts = [record.to_dict() for record in result.records]
    return {
        "retrieved_docs": doc_dicts,
        "source_failures": result.failed_sources,
        "retrieval_retry_count": state.get("retrieval_retry_count", 0),
        "latency_records": {**state.get("latency_records", {}), "retriever": (time.time() - start_time) * 1001},
    }

mutants_x_retriever_node__mutmut['_mutmut_orig'] = x_retriever_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_1'] = x_retriever_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_2'] = x_retriever_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_3'] = x_retriever_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_4'] = x_retriever_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_5'] = x_retriever_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_6'] = x_retriever_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_7'] = x_retriever_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_8'] = x_retriever_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_9'] = x_retriever_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_10'] = x_retriever_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_11'] = x_retriever_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_12'] = x_retriever_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_13'] = x_retriever_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_14'] = x_retriever_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_15'] = x_retriever_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_16'] = x_retriever_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_17'] = x_retriever_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_18'] = x_retriever_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_19'] = x_retriever_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_20'] = x_retriever_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_21'] = x_retriever_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_22'] = x_retriever_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_23'] = x_retriever_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_24'] = x_retriever_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_25'] = x_retriever_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_26'] = x_retriever_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_27'] = x_retriever_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_28'] = x_retriever_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_29'] = x_retriever_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_30'] = x_retriever_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_31'] = x_retriever_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_32'] = x_retriever_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_33'] = x_retriever_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_34'] = x_retriever_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_35'] = x_retriever_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_36'] = x_retriever_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_37'] = x_retriever_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_38'] = x_retriever_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_39'] = x_retriever_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_40'] = x_retriever_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_41'] = x_retriever_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_42'] = x_retriever_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_43'] = x_retriever_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_44'] = x_retriever_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_45'] = x_retriever_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_46'] = x_retriever_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_47'] = x_retriever_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_48'] = x_retriever_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_49'] = x_retriever_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_50'] = x_retriever_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_51'] = x_retriever_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_52'] = x_retriever_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_53'] = x_retriever_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_54'] = x_retriever_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_55'] = x_retriever_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_56'] = x_retriever_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_57'] = x_retriever_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_58'] = x_retriever_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_59'] = x_retriever_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_60'] = x_retriever_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_61'] = x_retriever_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_62'] = x_retriever_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_63'] = x_retriever_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_64'] = x_retriever_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_65'] = x_retriever_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_66'] = x_retriever_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_67'] = x_retriever_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_68'] = x_retriever_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_69'] = x_retriever_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_70'] = x_retriever_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_71'] = x_retriever_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_72'] = x_retriever_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_73'] = x_retriever_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_74'] = x_retriever_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_75'] = x_retriever_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_76'] = x_retriever_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_77'] = x_retriever_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_78'] = x_retriever_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_79'] = x_retriever_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_80'] = x_retriever_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_retriever_node__mutmut['x_retriever_node__mutmut_81'] = x_retriever_node__mutmut_81 # type: ignore # mutmut generated

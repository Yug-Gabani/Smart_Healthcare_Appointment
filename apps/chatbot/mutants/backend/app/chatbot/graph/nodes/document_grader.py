import time
from typing import Dict, Any
from backend.app.core.config import settings
from backend.app.chatbot.graph.state import ChatbotState
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_document_grader_node__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_document_grader_node__mutmut)
def document_grader_node(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_orig(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_1(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = None
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_2(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = None
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_3(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get(None, [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_4(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", None)
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_5(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get([])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_6(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", )
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_7(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("XXretrieved_docsXX", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_8(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("RETRIEVED_DOCS", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_9(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = None
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_10(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get(None, 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_11(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", None)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_12(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get(0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_13(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", )
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_14(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("XXretrieval_retry_countXX", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_15(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("RETRIEVAL_RETRY_COUNT", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_16(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 1)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_17(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = None

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_18(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") and state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_19(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get(None) or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_20(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("XXstandalone_queryXX") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_21(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("STANDALONE_QUERY") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_22(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get(None, "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_23(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", None)

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_24(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_25(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", )

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_26(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("XXuser_queryXX", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_27(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("USER_QUERY", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_28(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "XXXX")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_29(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = None
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_30(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get(None, [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_31(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", None)
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_32(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get([])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_33(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", )
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_34(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("XXroutesXX", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_35(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("ROUTES", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_36(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = None
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_37(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(None)
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_38(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r not in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_39(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["XXwebsite_helpXX", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_40(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["WEBSITE_HELP", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_41(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "XXhealth_generalXX"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_42(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "HEALTH_GENERAL"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_43(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_44(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "XXdocuments_relevantXX": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_45(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "DOCUMENTS_RELEVANT": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_46(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": False,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_47(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "XXlatency_recordsXX": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_48(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "LATENCY_RECORDS": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_49(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get(None, {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_50(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", None), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_51(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get({}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_52(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", ), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_53(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("XXlatency_recordsXX", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_54(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("LATENCY_RECORDS", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_55(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "XXdocument_graderXX": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_56(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "DOCUMENT_GRADER": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_57(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) / 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_58(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() + start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_59(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1001},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_60(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = None
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_61(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = True
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_62(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = None
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_63(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get(None, 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_64(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", None)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_65(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get(0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_66(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", )
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_67(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[1].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_68(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("XXscoreXX", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_69(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("SCORE", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_70(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 1.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_71(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = None
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_72(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.upper() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_73(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) >= 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_74(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 4]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_75(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = None
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_76(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            None
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_77(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(None)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_78(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok not in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_79(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").upper() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_80(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get(None, "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_81(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", None).lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_82(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_83(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", ).lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_84(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("XXcontentXX", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_85(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("CONTENT", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_86(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "XXXX").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_87(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD and matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_88(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score > settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_89(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = None

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_90(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = False

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_91(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant or retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_92(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_93(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count <= 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_94(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 3:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_95(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes or "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_96(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "XXwebsite_helpXX" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_97(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "WEBSITE_HELP" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_98(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" not in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_99(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "XXhealth_generalXX" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_100(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "HEALTH_GENERAL" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_101(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_102(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = None
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_103(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = None
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_104(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "XXdocuments_relevantXX": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_105(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "DOCUMENTS_RELEVANT": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_106(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": True,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_107(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "XXstandalone_queryXX": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_108(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "STANDALONE_QUERY": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_109(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "XXretrieval_retry_countXX": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_110(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "RETRIEVAL_RETRY_COUNT": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_111(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count - 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_112(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 2,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_113(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "XXlatency_recordsXX": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_114(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "LATENCY_RECORDS": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_115(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get(None, {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_116(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", None), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_117(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get({}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_118(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", ), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_119(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("XXlatency_recordsXX", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_120(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("LATENCY_RECORDS", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_121(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "XXdocument_graderXX": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_122(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "DOCUMENT_GRADER": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_123(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) / 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_124(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() + start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_125(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1001},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_126(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "XXdocuments_relevantXX": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_127(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "DOCUMENTS_RELEVANT": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_128(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": False,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_129(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "XXlatency_recordsXX": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_130(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "LATENCY_RECORDS": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_131(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get(None, {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_132(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", None), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_133(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get({}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_134(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", ), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_135(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("XXlatency_recordsXX", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_136(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("LATENCY_RECORDS", {}), "document_grader": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_137(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "XXdocument_graderXX": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_138(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "DOCUMENT_GRADER": (time.time() - start_time) * 1000},
    }


def x_document_grader_node__mutmut_139(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) / 1000},
    }


def x_document_grader_node__mutmut_140(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() + start_time) * 1000},
    }


def x_document_grader_node__mutmut_141(state: ChatbotState) -> Dict[str, Any]:
    """
    Node 7: Document Grader (Corrective RAG / CRAG)
    Grades retrieved chunks for relevance.
    If relevance is insufficient, triggers query reformulation and retrieval retry (up to 2 loops).
    """
    start_time = time.time()
    docs = state.get("retrieved_docs", [])
    retry_count = state.get("retrieval_retry_count", 0)
    query = state.get("standalone_query") or state.get("user_query", "")

    # If no retrieval was needed, skip
    routes = state.get("routes", [])
    needs_docs = any(r in routes for r in ["website_help", "health_general"])
    if not needs_docs:
        return {
            "documents_relevant": True,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    # Evaluate relevance
    is_relevant = False
    if docs:
        top_score = docs[0].get("score", 0.0)
        # Check if score exceeds threshold or if keywords appear in content
        q_tokens = [w.lower() for w in query.split() if len(w) > 3]
        matched_tokens = any(
            any(tok in d.get("content", "").lower() for tok in q_tokens)
            for d in docs
        )
        if top_score >= settings.RAG_RELEVANCE_THRESHOLD or matched_tokens:
            is_relevant = True

    # If not relevant and under retry limit, reformulate query
    if not is_relevant and retry_count < 2:
        if "website_help" in routes and "health_general" not in routes:
            reformed_query = f"PulseCare healthcare guide {query} policies features"
        else:
            reformed_query = query
        return {
            "documents_relevant": False,
            "standalone_query": reformed_query,
            "retrieval_retry_count": retry_count + 1,
            "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1000},
        }

    return {
        "documents_relevant": True,
        "latency_records": {**state.get("latency_records", {}), "document_grader": (time.time() - start_time) * 1001},
    }

mutants_x_document_grader_node__mutmut['_mutmut_orig'] = x_document_grader_node__mutmut_orig # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_1'] = x_document_grader_node__mutmut_1 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_2'] = x_document_grader_node__mutmut_2 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_3'] = x_document_grader_node__mutmut_3 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_4'] = x_document_grader_node__mutmut_4 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_5'] = x_document_grader_node__mutmut_5 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_6'] = x_document_grader_node__mutmut_6 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_7'] = x_document_grader_node__mutmut_7 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_8'] = x_document_grader_node__mutmut_8 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_9'] = x_document_grader_node__mutmut_9 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_10'] = x_document_grader_node__mutmut_10 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_11'] = x_document_grader_node__mutmut_11 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_12'] = x_document_grader_node__mutmut_12 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_13'] = x_document_grader_node__mutmut_13 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_14'] = x_document_grader_node__mutmut_14 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_15'] = x_document_grader_node__mutmut_15 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_16'] = x_document_grader_node__mutmut_16 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_17'] = x_document_grader_node__mutmut_17 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_18'] = x_document_grader_node__mutmut_18 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_19'] = x_document_grader_node__mutmut_19 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_20'] = x_document_grader_node__mutmut_20 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_21'] = x_document_grader_node__mutmut_21 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_22'] = x_document_grader_node__mutmut_22 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_23'] = x_document_grader_node__mutmut_23 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_24'] = x_document_grader_node__mutmut_24 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_25'] = x_document_grader_node__mutmut_25 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_26'] = x_document_grader_node__mutmut_26 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_27'] = x_document_grader_node__mutmut_27 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_28'] = x_document_grader_node__mutmut_28 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_29'] = x_document_grader_node__mutmut_29 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_30'] = x_document_grader_node__mutmut_30 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_31'] = x_document_grader_node__mutmut_31 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_32'] = x_document_grader_node__mutmut_32 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_33'] = x_document_grader_node__mutmut_33 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_34'] = x_document_grader_node__mutmut_34 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_35'] = x_document_grader_node__mutmut_35 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_36'] = x_document_grader_node__mutmut_36 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_37'] = x_document_grader_node__mutmut_37 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_38'] = x_document_grader_node__mutmut_38 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_39'] = x_document_grader_node__mutmut_39 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_40'] = x_document_grader_node__mutmut_40 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_41'] = x_document_grader_node__mutmut_41 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_42'] = x_document_grader_node__mutmut_42 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_43'] = x_document_grader_node__mutmut_43 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_44'] = x_document_grader_node__mutmut_44 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_45'] = x_document_grader_node__mutmut_45 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_46'] = x_document_grader_node__mutmut_46 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_47'] = x_document_grader_node__mutmut_47 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_48'] = x_document_grader_node__mutmut_48 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_49'] = x_document_grader_node__mutmut_49 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_50'] = x_document_grader_node__mutmut_50 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_51'] = x_document_grader_node__mutmut_51 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_52'] = x_document_grader_node__mutmut_52 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_53'] = x_document_grader_node__mutmut_53 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_54'] = x_document_grader_node__mutmut_54 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_55'] = x_document_grader_node__mutmut_55 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_56'] = x_document_grader_node__mutmut_56 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_57'] = x_document_grader_node__mutmut_57 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_58'] = x_document_grader_node__mutmut_58 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_59'] = x_document_grader_node__mutmut_59 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_60'] = x_document_grader_node__mutmut_60 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_61'] = x_document_grader_node__mutmut_61 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_62'] = x_document_grader_node__mutmut_62 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_63'] = x_document_grader_node__mutmut_63 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_64'] = x_document_grader_node__mutmut_64 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_65'] = x_document_grader_node__mutmut_65 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_66'] = x_document_grader_node__mutmut_66 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_67'] = x_document_grader_node__mutmut_67 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_68'] = x_document_grader_node__mutmut_68 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_69'] = x_document_grader_node__mutmut_69 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_70'] = x_document_grader_node__mutmut_70 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_71'] = x_document_grader_node__mutmut_71 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_72'] = x_document_grader_node__mutmut_72 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_73'] = x_document_grader_node__mutmut_73 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_74'] = x_document_grader_node__mutmut_74 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_75'] = x_document_grader_node__mutmut_75 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_76'] = x_document_grader_node__mutmut_76 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_77'] = x_document_grader_node__mutmut_77 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_78'] = x_document_grader_node__mutmut_78 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_79'] = x_document_grader_node__mutmut_79 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_80'] = x_document_grader_node__mutmut_80 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_81'] = x_document_grader_node__mutmut_81 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_82'] = x_document_grader_node__mutmut_82 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_83'] = x_document_grader_node__mutmut_83 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_84'] = x_document_grader_node__mutmut_84 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_85'] = x_document_grader_node__mutmut_85 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_86'] = x_document_grader_node__mutmut_86 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_87'] = x_document_grader_node__mutmut_87 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_88'] = x_document_grader_node__mutmut_88 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_89'] = x_document_grader_node__mutmut_89 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_90'] = x_document_grader_node__mutmut_90 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_91'] = x_document_grader_node__mutmut_91 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_92'] = x_document_grader_node__mutmut_92 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_93'] = x_document_grader_node__mutmut_93 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_94'] = x_document_grader_node__mutmut_94 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_95'] = x_document_grader_node__mutmut_95 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_96'] = x_document_grader_node__mutmut_96 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_97'] = x_document_grader_node__mutmut_97 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_98'] = x_document_grader_node__mutmut_98 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_99'] = x_document_grader_node__mutmut_99 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_100'] = x_document_grader_node__mutmut_100 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_101'] = x_document_grader_node__mutmut_101 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_102'] = x_document_grader_node__mutmut_102 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_103'] = x_document_grader_node__mutmut_103 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_104'] = x_document_grader_node__mutmut_104 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_105'] = x_document_grader_node__mutmut_105 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_106'] = x_document_grader_node__mutmut_106 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_107'] = x_document_grader_node__mutmut_107 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_108'] = x_document_grader_node__mutmut_108 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_109'] = x_document_grader_node__mutmut_109 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_110'] = x_document_grader_node__mutmut_110 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_111'] = x_document_grader_node__mutmut_111 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_112'] = x_document_grader_node__mutmut_112 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_113'] = x_document_grader_node__mutmut_113 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_114'] = x_document_grader_node__mutmut_114 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_115'] = x_document_grader_node__mutmut_115 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_116'] = x_document_grader_node__mutmut_116 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_117'] = x_document_grader_node__mutmut_117 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_118'] = x_document_grader_node__mutmut_118 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_119'] = x_document_grader_node__mutmut_119 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_120'] = x_document_grader_node__mutmut_120 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_121'] = x_document_grader_node__mutmut_121 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_122'] = x_document_grader_node__mutmut_122 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_123'] = x_document_grader_node__mutmut_123 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_124'] = x_document_grader_node__mutmut_124 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_125'] = x_document_grader_node__mutmut_125 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_126'] = x_document_grader_node__mutmut_126 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_127'] = x_document_grader_node__mutmut_127 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_128'] = x_document_grader_node__mutmut_128 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_129'] = x_document_grader_node__mutmut_129 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_130'] = x_document_grader_node__mutmut_130 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_131'] = x_document_grader_node__mutmut_131 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_132'] = x_document_grader_node__mutmut_132 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_133'] = x_document_grader_node__mutmut_133 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_134'] = x_document_grader_node__mutmut_134 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_135'] = x_document_grader_node__mutmut_135 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_136'] = x_document_grader_node__mutmut_136 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_137'] = x_document_grader_node__mutmut_137 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_138'] = x_document_grader_node__mutmut_138 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_139'] = x_document_grader_node__mutmut_139 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_140'] = x_document_grader_node__mutmut_140 # type: ignore # mutmut generated
mutants_x_document_grader_node__mutmut['x_document_grader_node__mutmut_141'] = x_document_grader_node__mutmut_141 # type: ignore # mutmut generated

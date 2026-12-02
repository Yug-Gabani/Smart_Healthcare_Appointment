import json
import re
from typing import List, Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import or_
from backend.app.core.config import settings
from backend.app.models.chatbot import KnowledgeDocumentChunk
from backend.app.chatbot.rag.embeddings import get_embedding, cosine_similarity
from backend.app.chatbot.rag.query_transform import expand_queries
from types import SimpleNamespace

# Optional cross-encoder model cache
_cross_encoder_model = None
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁRetrievedChunkǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated


class RetrievedChunk:
    @_mutmut_mutated(mutants_xǁRetrievedChunkǁ__init____mutmut)
    def __init__(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_orig(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_1(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = None
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_2(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = None
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_3(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = None
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_4(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = None
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_5(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = None
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_6(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = None
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_7(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = None
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_8(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = None
        self.last_updated = last_updated
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_9(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = None
        self.score = score
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_10(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = None
        self.metadata = metadata
    def xǁRetrievedChunkǁ__init____mutmut_11(
        self,
        chunk_id: int,
        doc_id: str,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: str,
        last_updated: str,
        score: float,
        metadata: Dict[str, Any],
    ):
        self.chunk_id = chunk_id
        self.doc_id = doc_id
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url
        self.last_updated = last_updated
        self.score = score
        self.metadata = None

    def to_citation(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "section": self.section,
            "source_url": self.source_url,
            "last_updated": self.last_updated,
            "snippet": self.content[:200] + "..." if len(self.content) > 200 else self.content,
        }

mutants_xǁRetrievedChunkǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_1'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_2'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_2') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_3'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_3') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_4'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_4') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_5'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_5') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_6'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_6') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_7'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_7') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_8'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_8') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_9'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_9') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_10'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_10') # type: ignore # mutmut generated
mutants_xǁRetrievedChunkǁ__init____mutmut['xǁRetrievedChunkǁ__init____mutmut_11'] = _mutmut_get_class_attribute(RetrievedChunk, 'xǁRetrievedChunkǁ__init____mutmut_11') # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__bm25_sparse_score__mutmut)
def _bm25_sparse_score(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_orig(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_1(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = None
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_2(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.upper()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_3(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = None
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_4(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 1.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_5(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = None
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_6(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(None)
        if count > 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_7(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count >= 0:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_8(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 1:
            score += 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_9(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score = 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_10(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score -= 1.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_11(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 - (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_12(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 2.0 + (count * 0.2)
    return score


def x__bm25_sparse_score__mutmut_13(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count / 0.2)
    return score


def x__bm25_sparse_score__mutmut_14(query_tokens: List[str], text: str) -> float:
    """Compute sparse keyword match score."""
    text_lower = text.lower()
    score = 0.0
    for tok in query_tokens:
        count = text_lower.count(tok)
        if count > 0:
            score += 1.0 + (count * 1.2)
    return score

mutants_x__bm25_sparse_score__mutmut['_mutmut_orig'] = x__bm25_sparse_score__mutmut_orig # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_1'] = x__bm25_sparse_score__mutmut_1 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_2'] = x__bm25_sparse_score__mutmut_2 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_3'] = x__bm25_sparse_score__mutmut_3 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_4'] = x__bm25_sparse_score__mutmut_4 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_5'] = x__bm25_sparse_score__mutmut_5 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_6'] = x__bm25_sparse_score__mutmut_6 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_7'] = x__bm25_sparse_score__mutmut_7 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_8'] = x__bm25_sparse_score__mutmut_8 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_9'] = x__bm25_sparse_score__mutmut_9 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_10'] = x__bm25_sparse_score__mutmut_10 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_11'] = x__bm25_sparse_score__mutmut_11 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_12'] = x__bm25_sparse_score__mutmut_12 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_13'] = x__bm25_sparse_score__mutmut_13 # type: ignore # mutmut generated
mutants_x__bm25_sparse_score__mutmut['x__bm25_sparse_score__mutmut_14'] = x__bm25_sparse_score__mutmut_14 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__rerank_candidates__mutmut)
def _rerank_candidates(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_orig(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_1(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 6,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_2(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_3(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = None
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_4(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.upper()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_5(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider != "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_6(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "XXcross-encoderXX":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_7(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "CROSS-ENCODER":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_8(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = None
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_9(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.upper()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_10(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = None
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_11(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.upper()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_12(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = None
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_13(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.upper()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_14(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = None
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_15(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.upper()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_16(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = None
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_17(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 1.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_18(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 or word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_19(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) >= 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_20(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 4 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_21(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word not in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_22(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus = 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_23(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus -= 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_24(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 1.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_25(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 or word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_26(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) >= 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_27(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 4 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_28(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word not in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_29(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus = 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_30(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus -= 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_31(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 1.2
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_32(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 or q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_33(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) >= 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_34(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 6 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_35(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower not in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_36(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus = 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_37(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus -= 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_38(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 1.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_39(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = None

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_40(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score - bonus

    candidates.sort(key=lambda x: x.score, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_41(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=None, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_42(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=None)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_43(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_44(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, )
    return candidates[:top_k]


def x__rerank_candidates__mutmut_45(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: None, reverse=True)
    return candidates[:top_k]


def x__rerank_candidates__mutmut_46(
    query: str,
    candidates: List[RetrievedChunk],
    top_k: int = 5,
) -> List[RetrievedChunk]:
    """
    Rerank candidates using a cross-encoder or fine-grained hybrid scorer.
    """
    if not candidates:
        return []

    provider = settings.RERANKER_PROVIDER.lower()
    if provider == "cross-encoder":
        global _cross_encoder_model
        try:
            if _cross_encoder_model is None:
                from sentence_transformers import CrossEncoder
                _cross_encoder_model = CrossEncoder(settings.RERANKER_MODEL)
            pairs = [[query, c.content] for c in candidates]
            scores = _cross_encoder_model.predict(pairs)
            for c, sc in zip(candidates, scores):
                c.score = float(sc)
            candidates.sort(key=lambda x: x.score, reverse=True)
            return candidates[:top_k]
        except Exception:
            pass  # Fall back to fine-grained ranker

    # Fallback fine-grained ranker: RRF score + Exact phrase bonus + Title bonus
    q_lower = query.lower()
    for c in candidates:
        content_lower = c.content.lower()
        title_lower = c.title.lower()
        section_lower = c.section.lower()
        
        bonus = 0.0
        # Exact keyword in title or section
        for word in q_lower.split():
            if len(word) > 3 and word in title_lower:
                bonus += 0.15
            if len(word) > 3 and word in section_lower:
                bonus += 0.20
        # Whole query phrase occurrence
        if len(q_lower) > 5 and q_lower in content_lower:
            bonus += 0.35
            
        c.score = c.score + bonus

    candidates.sort(key=lambda x: x.score, reverse=False)
    return candidates[:top_k]

mutants_x__rerank_candidates__mutmut['_mutmut_orig'] = x__rerank_candidates__mutmut_orig # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_1'] = x__rerank_candidates__mutmut_1 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_2'] = x__rerank_candidates__mutmut_2 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_3'] = x__rerank_candidates__mutmut_3 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_4'] = x__rerank_candidates__mutmut_4 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_5'] = x__rerank_candidates__mutmut_5 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_6'] = x__rerank_candidates__mutmut_6 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_7'] = x__rerank_candidates__mutmut_7 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_8'] = x__rerank_candidates__mutmut_8 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_9'] = x__rerank_candidates__mutmut_9 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_10'] = x__rerank_candidates__mutmut_10 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_11'] = x__rerank_candidates__mutmut_11 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_12'] = x__rerank_candidates__mutmut_12 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_13'] = x__rerank_candidates__mutmut_13 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_14'] = x__rerank_candidates__mutmut_14 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_15'] = x__rerank_candidates__mutmut_15 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_16'] = x__rerank_candidates__mutmut_16 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_17'] = x__rerank_candidates__mutmut_17 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_18'] = x__rerank_candidates__mutmut_18 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_19'] = x__rerank_candidates__mutmut_19 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_20'] = x__rerank_candidates__mutmut_20 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_21'] = x__rerank_candidates__mutmut_21 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_22'] = x__rerank_candidates__mutmut_22 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_23'] = x__rerank_candidates__mutmut_23 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_24'] = x__rerank_candidates__mutmut_24 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_25'] = x__rerank_candidates__mutmut_25 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_26'] = x__rerank_candidates__mutmut_26 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_27'] = x__rerank_candidates__mutmut_27 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_28'] = x__rerank_candidates__mutmut_28 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_29'] = x__rerank_candidates__mutmut_29 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_30'] = x__rerank_candidates__mutmut_30 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_31'] = x__rerank_candidates__mutmut_31 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_32'] = x__rerank_candidates__mutmut_32 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_33'] = x__rerank_candidates__mutmut_33 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_34'] = x__rerank_candidates__mutmut_34 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_35'] = x__rerank_candidates__mutmut_35 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_36'] = x__rerank_candidates__mutmut_36 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_37'] = x__rerank_candidates__mutmut_37 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_38'] = x__rerank_candidates__mutmut_38 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_39'] = x__rerank_candidates__mutmut_39 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_40'] = x__rerank_candidates__mutmut_40 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_41'] = x__rerank_candidates__mutmut_41 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_42'] = x__rerank_candidates__mutmut_42 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_43'] = x__rerank_candidates__mutmut_43 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_44'] = x__rerank_candidates__mutmut_44 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_45'] = x__rerank_candidates__mutmut_45 # type: ignore # mutmut generated
mutants_x__rerank_candidates__mutmut['x__rerank_candidates__mutmut_46'] = x__rerank_candidates__mutmut_46 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_hybrid_retrieve__mutmut)
async def hybrid_retrieve(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_orig(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_1(
    query: str,
    db: AsyncSession,
    top_k: int = 6,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_2(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = None
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_3(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(None)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_4(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = None
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_5(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(None) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_6(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = None

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_7(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(None, q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_8(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", None) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_9(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_10(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", ) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_11(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"XX\w+XX", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_12(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.upper()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_13(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) >= 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_14(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 3]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_15(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = None
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_16(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(None)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_17(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = None
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_18(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(None)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_19(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type != doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_20(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is not None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_21(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = None
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_22(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(None)
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_23(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = None
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_24(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(None)
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_25(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(None, KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_26(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), None))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_27(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_28(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), ))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_29(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id != user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_30(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = None
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_31(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(None)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_32(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = None
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_33(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_34(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = None
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_35(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(None)
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_36(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(None, "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_37(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), None))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_38(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join("../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_39(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_40(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(None), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_41(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "XX../../../../knowledge_baseXX"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_42(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../KNOWLEDGE_BASE"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_43(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(None, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_44(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, None, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_45(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=None)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_46(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_47(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_48(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, )
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_49(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=True)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_50(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = None
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_51(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(None)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_52(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = None
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_53(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_54(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = None
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_55(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = None
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_56(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = None

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_57(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = None
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_58(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = None
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_59(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(None)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_60(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = None
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_61(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(None)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_62(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(None, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_63(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, None) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_64(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_65(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, ) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_66(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = None
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_67(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = None

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_68(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(None, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_69(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, None)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_70(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_71(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, )

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_72(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = None
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_73(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(None, key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_74(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=None, reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_75(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=None)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_76(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_77(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_78(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], )
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_79(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: None, reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_80(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=False)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_81(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = None

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_82(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank - 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_83(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 2 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_84(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(None)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_85(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = None
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_86(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(None, key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_87(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=None, reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_88(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=None)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_89(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_90(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_91(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], )
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_92(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: None, reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_93(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=False)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_94(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = None

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_95(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank - 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_96(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 2 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_97(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(None)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_98(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = None
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_99(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 61
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_100(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = None
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_101(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = None
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_102(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = None
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_103(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = None
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_104(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) - (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_105(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 * (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_106(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (2.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_107(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf - r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_108(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 * (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_109(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (2.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_110(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf - r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_111(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level != "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_112(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "XXverified_clinicalXX":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_113(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "VERIFIED_CLINICAL":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_114(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score = 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_115(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score /= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_116(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 2.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_117(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = None
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_118(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if (ch.metadata_json) and False else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_119(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if (ch.metadata_json) or True else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_120(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(None) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_121(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            None
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_122(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=None,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_123(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=None,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_124(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=None,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_125(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=None,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_126(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=None,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_127(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=None,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_128(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=None,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_129(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=None,
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_130(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=None,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_131(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=None,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_132(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=None,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_133(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_134(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_135(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_136(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_137(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_138(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_139(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_140(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_141(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_142(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_143(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_144(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url and "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_145(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "XXXX",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_146(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=None, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_147(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=None)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_148(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_149(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, )
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_150(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: None, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_151(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=False)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_152(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = None

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_153(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = None
    return final_chunks


async def x_hybrid_retrieve__mutmut_154(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(None, top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_155(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, None, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_156(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, top_k=None)
    return final_chunks


async def x_hybrid_retrieve__mutmut_157(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(top_candidates, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_158(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_k=top_k)
    return final_chunks


async def x_hybrid_retrieve__mutmut_159(
    query: str,
    db: AsyncSession,
    top_k: int = 5,
    doc_type_filter: Optional[str] = None,
    min_trust_level: Optional[str] = None,
    user_id: Optional[int] = None,
) -> List[RetrievedChunk]:
    """
    Advanced Hybrid RAG Retrieval:
    1. Dense Vector Search with multiple expanded queries
    2. Sparse BM25-style keyword matching
    3. Reciprocal Rank Fusion (RRF)
    4. Cross-Encoder / Semantic Reranker (top 20-30 -> top 4-6)
    5. Metadata and trust level filtering
    """
    # 1. Expand queries for high recall
    expanded_queries = expand_queries(query)
    query_embeddings = [get_embedding(q) for q in expanded_queries]
    query_tokens = [tok for q in expanded_queries for tok in re.findall(r"\w+", q.lower()) if len(tok) > 2]

    # Fetch knowledge chunks from database
    stmt = select(KnowledgeDocumentChunk)
    if doc_type_filter:
        stmt = stmt.where(KnowledgeDocumentChunk.doc_type == doc_type_filter)
    if user_id is None:
        stmt = stmt.where(KnowledgeDocumentChunk.user_id.is_(None))
    else:
        stmt = stmt.where(or_(KnowledgeDocumentChunk.user_id.is_(None), KnowledgeDocumentChunk.user_id == user_id))
    # TODO: min_trust_level filtering can be added similarly
    
    result = await db.execute(stmt)
    chunks = result.scalars().all()
    if not chunks:
        # Auto‑ingest knowledge base documents on first use
        from backend.app.chatbot.rag.ingestion import ingest_directory
        import os
        kb_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../knowledge_base"))
        # Populate the DB without wiping any existing data (reindex=False)
        await ingest_directory(kb_dir, db, reindex=False)
        # Re‑run the query after ingestion
        result = await db.execute(stmt)
        chunks = result.scalars().all()
        if not chunks:
            return []

    # 2. Score chunks across Dense and Sparse channels
    dense_scores: Dict[int, float] = {}
    sparse_scores: Dict[int, float] = {}
    chunk_map: Dict[int, KnowledgeDocumentChunk] = {}

    for ch in chunks:
        chunk_map[ch.id] = ch
        emb = json.loads(ch.embedding_json)
        
        # Max cosine similarity across expanded query variants
        best_dense = max(cosine_similarity(q_emb, emb) for q_emb in query_embeddings)
        dense_scores[ch.id] = best_dense
        
        # Sparse keyword score
        sparse_scores[ch.id] = _bm25_sparse_score(query_tokens, ch.content)

    # 3. Compute RRF (Reciprocal Rank Fusion)
    # Rank by dense
    dense_ranked = sorted(dense_scores.keys(), key=lambda cid: dense_scores[cid], reverse=True)
    dense_ranks = {cid: rank + 1 for rank, cid in enumerate(dense_ranked)}

    # Rank by sparse
    sparse_ranked = sorted(sparse_scores.keys(), key=lambda cid: sparse_scores[cid], reverse=True)
    sparse_ranks = {cid: rank + 1 for rank, cid in enumerate(sparse_ranked)}

    # RRF formula: sum(1 / (60 + r))
    k_rrf = 60
    candidates: List[RetrievedChunk] = []
    
    for cid, ch in chunk_map.items():
        r_dense = dense_ranks[cid]
        r_sparse = sparse_ranks[cid]
        rrf_score = (1.0 / (k_rrf + r_dense)) + (1.0 / (k_rrf + r_sparse))
        
        # Boost verified clinical documentation
        if ch.trust_level == "verified_clinical":
            rrf_score *= 1.05

        meta = json.loads(ch.metadata_json) if ch.metadata_json else {}
        candidates.append(
            RetrievedChunk(
                chunk_id=ch.id,
                doc_id=ch.doc_id,
                title=ch.title,
                section=ch.section,
                content=ch.content,
                doc_type=ch.doc_type,
                trust_level=ch.trust_level,
                source_url=ch.source_url or "",
                last_updated=ch.last_updated,
                score=rrf_score,
                metadata=meta,
            )
        )

    # Sort initial candidate pool (top 20-30)
    candidates.sort(key=lambda x: x.score, reverse=True)
    top_candidates = candidates[: settings.RAG_TOP_K_RETRIEVAL]

    # 4. Cross-Encoder / Semantic Reranking to select final top_k
    final_chunks = _rerank_candidates(query, top_candidates, )
    return final_chunks

mutants_x_hybrid_retrieve__mutmut['_mutmut_orig'] = x_hybrid_retrieve__mutmut_orig # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_1'] = x_hybrid_retrieve__mutmut_1 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_2'] = x_hybrid_retrieve__mutmut_2 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_3'] = x_hybrid_retrieve__mutmut_3 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_4'] = x_hybrid_retrieve__mutmut_4 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_5'] = x_hybrid_retrieve__mutmut_5 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_6'] = x_hybrid_retrieve__mutmut_6 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_7'] = x_hybrid_retrieve__mutmut_7 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_8'] = x_hybrid_retrieve__mutmut_8 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_9'] = x_hybrid_retrieve__mutmut_9 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_10'] = x_hybrid_retrieve__mutmut_10 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_11'] = x_hybrid_retrieve__mutmut_11 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_12'] = x_hybrid_retrieve__mutmut_12 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_13'] = x_hybrid_retrieve__mutmut_13 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_14'] = x_hybrid_retrieve__mutmut_14 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_15'] = x_hybrid_retrieve__mutmut_15 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_16'] = x_hybrid_retrieve__mutmut_16 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_17'] = x_hybrid_retrieve__mutmut_17 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_18'] = x_hybrid_retrieve__mutmut_18 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_19'] = x_hybrid_retrieve__mutmut_19 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_20'] = x_hybrid_retrieve__mutmut_20 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_21'] = x_hybrid_retrieve__mutmut_21 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_22'] = x_hybrid_retrieve__mutmut_22 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_23'] = x_hybrid_retrieve__mutmut_23 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_24'] = x_hybrid_retrieve__mutmut_24 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_25'] = x_hybrid_retrieve__mutmut_25 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_26'] = x_hybrid_retrieve__mutmut_26 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_27'] = x_hybrid_retrieve__mutmut_27 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_28'] = x_hybrid_retrieve__mutmut_28 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_29'] = x_hybrid_retrieve__mutmut_29 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_30'] = x_hybrid_retrieve__mutmut_30 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_31'] = x_hybrid_retrieve__mutmut_31 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_32'] = x_hybrid_retrieve__mutmut_32 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_33'] = x_hybrid_retrieve__mutmut_33 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_34'] = x_hybrid_retrieve__mutmut_34 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_35'] = x_hybrid_retrieve__mutmut_35 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_36'] = x_hybrid_retrieve__mutmut_36 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_37'] = x_hybrid_retrieve__mutmut_37 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_38'] = x_hybrid_retrieve__mutmut_38 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_39'] = x_hybrid_retrieve__mutmut_39 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_40'] = x_hybrid_retrieve__mutmut_40 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_41'] = x_hybrid_retrieve__mutmut_41 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_42'] = x_hybrid_retrieve__mutmut_42 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_43'] = x_hybrid_retrieve__mutmut_43 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_44'] = x_hybrid_retrieve__mutmut_44 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_45'] = x_hybrid_retrieve__mutmut_45 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_46'] = x_hybrid_retrieve__mutmut_46 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_47'] = x_hybrid_retrieve__mutmut_47 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_48'] = x_hybrid_retrieve__mutmut_48 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_49'] = x_hybrid_retrieve__mutmut_49 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_50'] = x_hybrid_retrieve__mutmut_50 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_51'] = x_hybrid_retrieve__mutmut_51 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_52'] = x_hybrid_retrieve__mutmut_52 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_53'] = x_hybrid_retrieve__mutmut_53 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_54'] = x_hybrid_retrieve__mutmut_54 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_55'] = x_hybrid_retrieve__mutmut_55 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_56'] = x_hybrid_retrieve__mutmut_56 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_57'] = x_hybrid_retrieve__mutmut_57 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_58'] = x_hybrid_retrieve__mutmut_58 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_59'] = x_hybrid_retrieve__mutmut_59 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_60'] = x_hybrid_retrieve__mutmut_60 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_61'] = x_hybrid_retrieve__mutmut_61 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_62'] = x_hybrid_retrieve__mutmut_62 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_63'] = x_hybrid_retrieve__mutmut_63 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_64'] = x_hybrid_retrieve__mutmut_64 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_65'] = x_hybrid_retrieve__mutmut_65 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_66'] = x_hybrid_retrieve__mutmut_66 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_67'] = x_hybrid_retrieve__mutmut_67 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_68'] = x_hybrid_retrieve__mutmut_68 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_69'] = x_hybrid_retrieve__mutmut_69 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_70'] = x_hybrid_retrieve__mutmut_70 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_71'] = x_hybrid_retrieve__mutmut_71 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_72'] = x_hybrid_retrieve__mutmut_72 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_73'] = x_hybrid_retrieve__mutmut_73 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_74'] = x_hybrid_retrieve__mutmut_74 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_75'] = x_hybrid_retrieve__mutmut_75 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_76'] = x_hybrid_retrieve__mutmut_76 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_77'] = x_hybrid_retrieve__mutmut_77 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_78'] = x_hybrid_retrieve__mutmut_78 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_79'] = x_hybrid_retrieve__mutmut_79 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_80'] = x_hybrid_retrieve__mutmut_80 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_81'] = x_hybrid_retrieve__mutmut_81 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_82'] = x_hybrid_retrieve__mutmut_82 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_83'] = x_hybrid_retrieve__mutmut_83 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_84'] = x_hybrid_retrieve__mutmut_84 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_85'] = x_hybrid_retrieve__mutmut_85 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_86'] = x_hybrid_retrieve__mutmut_86 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_87'] = x_hybrid_retrieve__mutmut_87 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_88'] = x_hybrid_retrieve__mutmut_88 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_89'] = x_hybrid_retrieve__mutmut_89 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_90'] = x_hybrid_retrieve__mutmut_90 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_91'] = x_hybrid_retrieve__mutmut_91 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_92'] = x_hybrid_retrieve__mutmut_92 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_93'] = x_hybrid_retrieve__mutmut_93 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_94'] = x_hybrid_retrieve__mutmut_94 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_95'] = x_hybrid_retrieve__mutmut_95 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_96'] = x_hybrid_retrieve__mutmut_96 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_97'] = x_hybrid_retrieve__mutmut_97 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_98'] = x_hybrid_retrieve__mutmut_98 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_99'] = x_hybrid_retrieve__mutmut_99 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_100'] = x_hybrid_retrieve__mutmut_100 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_101'] = x_hybrid_retrieve__mutmut_101 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_102'] = x_hybrid_retrieve__mutmut_102 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_103'] = x_hybrid_retrieve__mutmut_103 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_104'] = x_hybrid_retrieve__mutmut_104 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_105'] = x_hybrid_retrieve__mutmut_105 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_106'] = x_hybrid_retrieve__mutmut_106 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_107'] = x_hybrid_retrieve__mutmut_107 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_108'] = x_hybrid_retrieve__mutmut_108 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_109'] = x_hybrid_retrieve__mutmut_109 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_110'] = x_hybrid_retrieve__mutmut_110 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_111'] = x_hybrid_retrieve__mutmut_111 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_112'] = x_hybrid_retrieve__mutmut_112 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_113'] = x_hybrid_retrieve__mutmut_113 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_114'] = x_hybrid_retrieve__mutmut_114 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_115'] = x_hybrid_retrieve__mutmut_115 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_116'] = x_hybrid_retrieve__mutmut_116 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_117'] = x_hybrid_retrieve__mutmut_117 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_118'] = x_hybrid_retrieve__mutmut_118 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_119'] = x_hybrid_retrieve__mutmut_119 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_120'] = x_hybrid_retrieve__mutmut_120 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_121'] = x_hybrid_retrieve__mutmut_121 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_122'] = x_hybrid_retrieve__mutmut_122 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_123'] = x_hybrid_retrieve__mutmut_123 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_124'] = x_hybrid_retrieve__mutmut_124 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_125'] = x_hybrid_retrieve__mutmut_125 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_126'] = x_hybrid_retrieve__mutmut_126 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_127'] = x_hybrid_retrieve__mutmut_127 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_128'] = x_hybrid_retrieve__mutmut_128 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_129'] = x_hybrid_retrieve__mutmut_129 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_130'] = x_hybrid_retrieve__mutmut_130 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_131'] = x_hybrid_retrieve__mutmut_131 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_132'] = x_hybrid_retrieve__mutmut_132 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_133'] = x_hybrid_retrieve__mutmut_133 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_134'] = x_hybrid_retrieve__mutmut_134 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_135'] = x_hybrid_retrieve__mutmut_135 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_136'] = x_hybrid_retrieve__mutmut_136 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_137'] = x_hybrid_retrieve__mutmut_137 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_138'] = x_hybrid_retrieve__mutmut_138 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_139'] = x_hybrid_retrieve__mutmut_139 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_140'] = x_hybrid_retrieve__mutmut_140 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_141'] = x_hybrid_retrieve__mutmut_141 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_142'] = x_hybrid_retrieve__mutmut_142 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_143'] = x_hybrid_retrieve__mutmut_143 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_144'] = x_hybrid_retrieve__mutmut_144 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_145'] = x_hybrid_retrieve__mutmut_145 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_146'] = x_hybrid_retrieve__mutmut_146 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_147'] = x_hybrid_retrieve__mutmut_147 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_148'] = x_hybrid_retrieve__mutmut_148 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_149'] = x_hybrid_retrieve__mutmut_149 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_150'] = x_hybrid_retrieve__mutmut_150 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_151'] = x_hybrid_retrieve__mutmut_151 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_152'] = x_hybrid_retrieve__mutmut_152 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_153'] = x_hybrid_retrieve__mutmut_153 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_154'] = x_hybrid_retrieve__mutmut_154 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_155'] = x_hybrid_retrieve__mutmut_155 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_156'] = x_hybrid_retrieve__mutmut_156 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_157'] = x_hybrid_retrieve__mutmut_157 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_158'] = x_hybrid_retrieve__mutmut_158 # type: ignore # mutmut generated
mutants_x_hybrid_retrieve__mutmut['x_hybrid_retrieve__mutmut_159'] = x_hybrid_retrieve__mutmut_159 # type: ignore # mutmut generated

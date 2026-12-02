import os
import re
import json
from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import delete
from backend.app.models.chatbot import KnowledgeDocumentChunk
from backend.app.chatbot.rag.embeddings import get_embedding
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁDocumentChunkǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated


class DocumentChunk:
    @_mutmut_mutated(mutants_xǁDocumentChunkǁ__init____mutmut)
    def __init__(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_orig(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_1(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = None
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_2(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = None
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_3(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = None
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_4(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = None
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_5(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = None
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_6(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = None
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_7(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = None
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_8(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = None
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_9(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url and ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_10(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or "XXXX"
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_11(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = None
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_12(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated and datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_13(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime(None)
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_14(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(None).strftime("%Y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_15(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("XX%Y-%m-%dXX")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_16(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%y-%m-%d")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_17(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%M-%D")
        self.metadata = metadata or {}
    def xǁDocumentChunkǁ__init____mutmut_18(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = None
    def xǁDocumentChunkǁ__init____mutmut_19(
        self,
        doc_id: str,
        chunk_index: int,
        title: str,
        section: str,
        content: str,
        doc_type: str,
        trust_level: str,
        source_url: Optional[str] = None,
        last_updated: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.doc_id = doc_id
        self.chunk_index = chunk_index
        self.title = title
        self.section = section
        self.content = content
        self.doc_type = doc_type
        self.trust_level = trust_level
        self.source_url = source_url or ""
        self.last_updated = last_updated or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.metadata = metadata and {}

mutants_xǁDocumentChunkǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_1'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_2'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_2') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_3'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_3') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_4'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_4') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_5'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_5') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_6'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_6') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_7'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_7') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_8'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_8') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_9'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_9') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_10'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_10') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_11'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_11') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_12'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_12') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_13'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_13') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_14'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_14') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_15'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_15') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_16'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_16') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_17'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_17') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_18'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_18') # type: ignore # mutmut generated
mutants_xǁDocumentChunkǁ__init____mutmut['xǁDocumentChunkǁ__init____mutmut_19'] = _mutmut_get_class_attribute(DocumentChunk, 'xǁDocumentChunkǁ__init____mutmut_19') # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_parse_markdown_document__mutmut)
def parse_markdown_document(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_orig(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_1(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = None
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_2(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(None)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_3(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = None
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_4(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(None)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_5(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[1]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_6(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(None, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_7(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, None, encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_8(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding=None) as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_9(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open("r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_10(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_11(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", ) as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_12(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "XXrXX", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_13(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "R", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_14(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="XXutf-8XX") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_15(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="UTF-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_16(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = None

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_17(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = None
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_18(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if ("faq" in doc_id.lower()) and False else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_19(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if ("faq" in doc_id.lower()) or True else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_20(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "XXfaqXX" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_21(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "FAQ" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_22(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "XXfaqXX" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_23(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "FAQ" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_24(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" not in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_25(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.upper() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_26(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if ("policy" in doc_id.lower()) and False else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_27(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if ("policy" in doc_id.lower()) or True else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_28(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "XXpolicyXX" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_29(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "POLICY" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_30(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "XXpolicyXX" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_31(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "POLICY" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_32(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" not in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_33(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.upper() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_34(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if ("medical" in doc_id.lower()) and False else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_35(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if ("medical" in doc_id.lower()) or True else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_36(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "XXmedical_guideXX" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_37(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "MEDICAL_GUIDE" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_38(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "XXmedicalXX" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_39(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "MEDICAL" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_40(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" not in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_41(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.upper() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_42(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "XXfeatureXX"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_43(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "FEATURE"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_44(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = None

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_45(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if (doc_type == "medical_guide") and False else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_46(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if (doc_type == "medical_guide") or True else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_47(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "XXverified_clinicalXX" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_48(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "VERIFIED_CLINICAL" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_49(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type != "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_50(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "XXmedical_guideXX" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_51(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "MEDICAL_GUIDE" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_52(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "XXofficialXX"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_53(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "OFFICIAL"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_54(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = None
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_55(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(None, text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_56(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", None, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_57(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, None)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_58(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_59(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_60(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, )
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_61(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"XX^#\s+(.+)$XX", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_62(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = None

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_63(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if (title_match) and False else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_64(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if (title_match) or True else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_65(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(None).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_66(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(2).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_67(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace(None, " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_68(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", None).title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_69(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace(" ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_70(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", ).title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_71(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("XX_XX", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_72(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", "XX XX").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_73(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = None
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_74(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(None, text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_75(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", None)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_76(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_77(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", )
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_78(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.rsplit(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_79(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"XX\n(?=##+\s+)XX", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_80(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = None
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_81(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = None

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_82(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 1

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_83(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = None
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_84(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_85(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = None
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_86(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(None, section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_87(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", None, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_88(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, None)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_89(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_90(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_91(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, )
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_92(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"XX^##+\s+(.+)$XX", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_93(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = None

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_94(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if (header_match) and False else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_95(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if (header_match) or True else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_96(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(None).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_97(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(2).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_98(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "XXGeneralXX"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_99(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "general"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_100(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "GENERAL"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_101(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = None

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_102(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            None
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_103(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=None,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_104(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=None,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_105(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=None,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_106(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=None,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_107(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=None,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_108(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=None,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_109(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=None,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_110(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=None,
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_111(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=None,
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_112(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata=None,
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_113(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_114(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_115(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_116(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_117(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_118(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_119(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_120(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_121(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_122(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_123(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime(None),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_124(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(None).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_125(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("XX%Y-%m-%dXX"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_126(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_127(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%M-%D"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_128(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"XXfilenameXX": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_129(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"FILENAME": filename, "section": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_130(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "XXsectionXX": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_131(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "SECTION": section_name},
            )
        )
        chunk_index += 1

    return chunks


def x_parse_markdown_document__mutmut_132(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index = 1

    return chunks


def x_parse_markdown_document__mutmut_133(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index -= 1

    return chunks


def x_parse_markdown_document__mutmut_134(filepath: str) -> List[DocumentChunk]:
    """
    Parse a Markdown file using structure-aware semantic chunking.
    Extracts headers to build contextual chunks with parent metadata.
    """
    filename = os.path.basename(filepath)
    doc_id = os.path.splitext(filename)[0]
    
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Determine document type and trust level based on file naming or frontmatter
    doc_type = "faq" if "faq" in doc_id.lower() else (
        "policy" if "policy" in doc_id.lower() else (
            "medical_guide" if "medical" in doc_id.lower() else "feature"
        )
    )
    trust_level = "verified_clinical" if doc_type == "medical_guide" else "official"

    # Extract main title (first #)
    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    doc_title = title_match.group(1).strip() if title_match else doc_id.replace("_", " ").title()

    # Split document by section headers (## or ###)
    sections = re.split(r"\n(?=##+\s+)", text)
    chunks: List[DocumentChunk] = []
    chunk_index = 0

    for section_text in sections:
        section_text = section_text.strip()
        if not section_text:
            continue

        # Extract section header
        header_match = re.match(r"^##+\s+(.+)$", section_text, re.MULTILINE)
        section_name = header_match.group(1).strip() if header_match else "General"

        # Prepend contextual header to enforce grounding
        contextual_content = f"[{doc_title} > {section_name}]\n{section_text}"

        chunks.append(
            DocumentChunk(
                doc_id=doc_id,
                chunk_index=chunk_index,
                title=doc_title,
                section=section_name,
                content=contextual_content,
                doc_type=doc_type,
                trust_level=trust_level,
                source_url=f"/docs/{filename}",
                last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                metadata={"filename": filename, "section": section_name},
            )
        )
        chunk_index += 2

    return chunks

mutants_x_parse_markdown_document__mutmut['_mutmut_orig'] = x_parse_markdown_document__mutmut_orig # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_1'] = x_parse_markdown_document__mutmut_1 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_2'] = x_parse_markdown_document__mutmut_2 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_3'] = x_parse_markdown_document__mutmut_3 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_4'] = x_parse_markdown_document__mutmut_4 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_5'] = x_parse_markdown_document__mutmut_5 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_6'] = x_parse_markdown_document__mutmut_6 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_7'] = x_parse_markdown_document__mutmut_7 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_8'] = x_parse_markdown_document__mutmut_8 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_9'] = x_parse_markdown_document__mutmut_9 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_10'] = x_parse_markdown_document__mutmut_10 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_11'] = x_parse_markdown_document__mutmut_11 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_12'] = x_parse_markdown_document__mutmut_12 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_13'] = x_parse_markdown_document__mutmut_13 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_14'] = x_parse_markdown_document__mutmut_14 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_15'] = x_parse_markdown_document__mutmut_15 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_16'] = x_parse_markdown_document__mutmut_16 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_17'] = x_parse_markdown_document__mutmut_17 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_18'] = x_parse_markdown_document__mutmut_18 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_19'] = x_parse_markdown_document__mutmut_19 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_20'] = x_parse_markdown_document__mutmut_20 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_21'] = x_parse_markdown_document__mutmut_21 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_22'] = x_parse_markdown_document__mutmut_22 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_23'] = x_parse_markdown_document__mutmut_23 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_24'] = x_parse_markdown_document__mutmut_24 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_25'] = x_parse_markdown_document__mutmut_25 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_26'] = x_parse_markdown_document__mutmut_26 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_27'] = x_parse_markdown_document__mutmut_27 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_28'] = x_parse_markdown_document__mutmut_28 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_29'] = x_parse_markdown_document__mutmut_29 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_30'] = x_parse_markdown_document__mutmut_30 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_31'] = x_parse_markdown_document__mutmut_31 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_32'] = x_parse_markdown_document__mutmut_32 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_33'] = x_parse_markdown_document__mutmut_33 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_34'] = x_parse_markdown_document__mutmut_34 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_35'] = x_parse_markdown_document__mutmut_35 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_36'] = x_parse_markdown_document__mutmut_36 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_37'] = x_parse_markdown_document__mutmut_37 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_38'] = x_parse_markdown_document__mutmut_38 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_39'] = x_parse_markdown_document__mutmut_39 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_40'] = x_parse_markdown_document__mutmut_40 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_41'] = x_parse_markdown_document__mutmut_41 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_42'] = x_parse_markdown_document__mutmut_42 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_43'] = x_parse_markdown_document__mutmut_43 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_44'] = x_parse_markdown_document__mutmut_44 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_45'] = x_parse_markdown_document__mutmut_45 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_46'] = x_parse_markdown_document__mutmut_46 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_47'] = x_parse_markdown_document__mutmut_47 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_48'] = x_parse_markdown_document__mutmut_48 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_49'] = x_parse_markdown_document__mutmut_49 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_50'] = x_parse_markdown_document__mutmut_50 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_51'] = x_parse_markdown_document__mutmut_51 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_52'] = x_parse_markdown_document__mutmut_52 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_53'] = x_parse_markdown_document__mutmut_53 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_54'] = x_parse_markdown_document__mutmut_54 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_55'] = x_parse_markdown_document__mutmut_55 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_56'] = x_parse_markdown_document__mutmut_56 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_57'] = x_parse_markdown_document__mutmut_57 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_58'] = x_parse_markdown_document__mutmut_58 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_59'] = x_parse_markdown_document__mutmut_59 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_60'] = x_parse_markdown_document__mutmut_60 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_61'] = x_parse_markdown_document__mutmut_61 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_62'] = x_parse_markdown_document__mutmut_62 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_63'] = x_parse_markdown_document__mutmut_63 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_64'] = x_parse_markdown_document__mutmut_64 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_65'] = x_parse_markdown_document__mutmut_65 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_66'] = x_parse_markdown_document__mutmut_66 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_67'] = x_parse_markdown_document__mutmut_67 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_68'] = x_parse_markdown_document__mutmut_68 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_69'] = x_parse_markdown_document__mutmut_69 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_70'] = x_parse_markdown_document__mutmut_70 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_71'] = x_parse_markdown_document__mutmut_71 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_72'] = x_parse_markdown_document__mutmut_72 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_73'] = x_parse_markdown_document__mutmut_73 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_74'] = x_parse_markdown_document__mutmut_74 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_75'] = x_parse_markdown_document__mutmut_75 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_76'] = x_parse_markdown_document__mutmut_76 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_77'] = x_parse_markdown_document__mutmut_77 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_78'] = x_parse_markdown_document__mutmut_78 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_79'] = x_parse_markdown_document__mutmut_79 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_80'] = x_parse_markdown_document__mutmut_80 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_81'] = x_parse_markdown_document__mutmut_81 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_82'] = x_parse_markdown_document__mutmut_82 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_83'] = x_parse_markdown_document__mutmut_83 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_84'] = x_parse_markdown_document__mutmut_84 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_85'] = x_parse_markdown_document__mutmut_85 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_86'] = x_parse_markdown_document__mutmut_86 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_87'] = x_parse_markdown_document__mutmut_87 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_88'] = x_parse_markdown_document__mutmut_88 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_89'] = x_parse_markdown_document__mutmut_89 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_90'] = x_parse_markdown_document__mutmut_90 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_91'] = x_parse_markdown_document__mutmut_91 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_92'] = x_parse_markdown_document__mutmut_92 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_93'] = x_parse_markdown_document__mutmut_93 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_94'] = x_parse_markdown_document__mutmut_94 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_95'] = x_parse_markdown_document__mutmut_95 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_96'] = x_parse_markdown_document__mutmut_96 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_97'] = x_parse_markdown_document__mutmut_97 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_98'] = x_parse_markdown_document__mutmut_98 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_99'] = x_parse_markdown_document__mutmut_99 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_100'] = x_parse_markdown_document__mutmut_100 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_101'] = x_parse_markdown_document__mutmut_101 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_102'] = x_parse_markdown_document__mutmut_102 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_103'] = x_parse_markdown_document__mutmut_103 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_104'] = x_parse_markdown_document__mutmut_104 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_105'] = x_parse_markdown_document__mutmut_105 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_106'] = x_parse_markdown_document__mutmut_106 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_107'] = x_parse_markdown_document__mutmut_107 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_108'] = x_parse_markdown_document__mutmut_108 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_109'] = x_parse_markdown_document__mutmut_109 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_110'] = x_parse_markdown_document__mutmut_110 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_111'] = x_parse_markdown_document__mutmut_111 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_112'] = x_parse_markdown_document__mutmut_112 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_113'] = x_parse_markdown_document__mutmut_113 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_114'] = x_parse_markdown_document__mutmut_114 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_115'] = x_parse_markdown_document__mutmut_115 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_116'] = x_parse_markdown_document__mutmut_116 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_117'] = x_parse_markdown_document__mutmut_117 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_118'] = x_parse_markdown_document__mutmut_118 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_119'] = x_parse_markdown_document__mutmut_119 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_120'] = x_parse_markdown_document__mutmut_120 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_121'] = x_parse_markdown_document__mutmut_121 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_122'] = x_parse_markdown_document__mutmut_122 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_123'] = x_parse_markdown_document__mutmut_123 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_124'] = x_parse_markdown_document__mutmut_124 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_125'] = x_parse_markdown_document__mutmut_125 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_126'] = x_parse_markdown_document__mutmut_126 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_127'] = x_parse_markdown_document__mutmut_127 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_128'] = x_parse_markdown_document__mutmut_128 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_129'] = x_parse_markdown_document__mutmut_129 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_130'] = x_parse_markdown_document__mutmut_130 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_131'] = x_parse_markdown_document__mutmut_131 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_132'] = x_parse_markdown_document__mutmut_132 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_133'] = x_parse_markdown_document__mutmut_133 # type: ignore # mutmut generated
mutants_x_parse_markdown_document__mutmut['x_parse_markdown_document__mutmut_134'] = x_parse_markdown_document__mutmut_134 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_ingest_directory__mutmut)
async def ingest_directory(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_orig(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_1(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = False,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_2(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_3(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(None):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_4(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = None
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_5(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = None

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_6(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 1

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_7(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(None):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_8(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = None
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_9(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].upper()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_10(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(None)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_11(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[2].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_12(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext not in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_13(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in ["XX.mdXX", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_14(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".MD", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_15(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", "XX.txtXX"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_16(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".TXT"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_17(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = None
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_18(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(None, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_19(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, None)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_20(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_21(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, )
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_22(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = None
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_23(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(None)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_24(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(None)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_25(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count = 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_26(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count -= 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_27(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 2

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_28(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = None
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_29(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(None)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_30(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = None
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_31(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=None,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_32(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=None,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_33(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=None,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_34(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=None,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_35(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=None,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_36(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=None,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_37(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=None,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_38(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=None,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_39(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=None,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_40(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=None,
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_41(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=None,
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_42(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_43(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_44(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_45(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_46(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_47(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_48(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_49(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_50(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_51(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_52(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_53(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(None),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_54(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(None),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_55(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(None)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_56(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "XXstatusXX": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_57(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "STATUS": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_58(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "XXsuccessXX",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_59(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "SUCCESS",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_60(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "XXdocuments_ingestedXX": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_61(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "DOCUMENTS_INGESTED": doc_count,
        "total_chunks": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_62(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "XXtotal_chunksXX": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_63(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "TOTAL_CHUNKS": len(all_chunks),
        "message": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_64(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "XXmessageXX": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }


async def x_ingest_directory__mutmut_65(
    directory_path: str,
    db: AsyncSession,
    reindex: bool = True,
) -> Dict[str, Any]:
    """
    Ingest all documentation files from a directory into the database.
    Computes vector embeddings and saves parent-child chunk records.
    """
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    all_chunks: List[DocumentChunk] = []
    doc_count = 0

    for root, _, files in os.walk(directory_path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in [".md", ".txt"]:
                filepath = os.path.join(root, file)
                doc_chunks = parse_markdown_document(filepath)
                all_chunks.extend(doc_chunks)
                doc_count += 1

    if reindex:
        # Clear existing knowledge chunks
        await db.execute(delete(KnowledgeDocumentChunk))
        await db.commit()

    # Generate embeddings and persist chunks
    for chunk in all_chunks:
        # Embed chunk content
        emb = get_embedding(chunk.content)
        
        db_chunk = KnowledgeDocumentChunk(
            doc_id=chunk.doc_id,
            chunk_index=chunk.chunk_index,
            title=chunk.title,
            section=chunk.section,
            content=chunk.content,
            doc_type=chunk.doc_type,
            trust_level=chunk.trust_level,
            source_url=chunk.source_url,
            last_updated=chunk.last_updated,
            embedding_json=json.dumps(emb),
            metadata_json=json.dumps(chunk.metadata),
        )
        db.add(db_chunk)

    await db.commit()

    return {
        "status": "success",
        "documents_ingested": doc_count,
        "total_chunks": len(all_chunks),
        "MESSAGE": f"Successfully ingested {len(all_chunks)} chunks from {doc_count} documents.",
    }

mutants_x_ingest_directory__mutmut['_mutmut_orig'] = x_ingest_directory__mutmut_orig # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_1'] = x_ingest_directory__mutmut_1 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_2'] = x_ingest_directory__mutmut_2 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_3'] = x_ingest_directory__mutmut_3 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_4'] = x_ingest_directory__mutmut_4 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_5'] = x_ingest_directory__mutmut_5 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_6'] = x_ingest_directory__mutmut_6 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_7'] = x_ingest_directory__mutmut_7 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_8'] = x_ingest_directory__mutmut_8 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_9'] = x_ingest_directory__mutmut_9 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_10'] = x_ingest_directory__mutmut_10 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_11'] = x_ingest_directory__mutmut_11 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_12'] = x_ingest_directory__mutmut_12 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_13'] = x_ingest_directory__mutmut_13 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_14'] = x_ingest_directory__mutmut_14 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_15'] = x_ingest_directory__mutmut_15 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_16'] = x_ingest_directory__mutmut_16 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_17'] = x_ingest_directory__mutmut_17 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_18'] = x_ingest_directory__mutmut_18 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_19'] = x_ingest_directory__mutmut_19 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_20'] = x_ingest_directory__mutmut_20 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_21'] = x_ingest_directory__mutmut_21 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_22'] = x_ingest_directory__mutmut_22 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_23'] = x_ingest_directory__mutmut_23 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_24'] = x_ingest_directory__mutmut_24 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_25'] = x_ingest_directory__mutmut_25 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_26'] = x_ingest_directory__mutmut_26 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_27'] = x_ingest_directory__mutmut_27 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_28'] = x_ingest_directory__mutmut_28 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_29'] = x_ingest_directory__mutmut_29 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_30'] = x_ingest_directory__mutmut_30 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_31'] = x_ingest_directory__mutmut_31 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_32'] = x_ingest_directory__mutmut_32 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_33'] = x_ingest_directory__mutmut_33 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_34'] = x_ingest_directory__mutmut_34 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_35'] = x_ingest_directory__mutmut_35 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_36'] = x_ingest_directory__mutmut_36 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_37'] = x_ingest_directory__mutmut_37 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_38'] = x_ingest_directory__mutmut_38 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_39'] = x_ingest_directory__mutmut_39 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_40'] = x_ingest_directory__mutmut_40 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_41'] = x_ingest_directory__mutmut_41 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_42'] = x_ingest_directory__mutmut_42 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_43'] = x_ingest_directory__mutmut_43 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_44'] = x_ingest_directory__mutmut_44 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_45'] = x_ingest_directory__mutmut_45 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_46'] = x_ingest_directory__mutmut_46 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_47'] = x_ingest_directory__mutmut_47 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_48'] = x_ingest_directory__mutmut_48 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_49'] = x_ingest_directory__mutmut_49 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_50'] = x_ingest_directory__mutmut_50 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_51'] = x_ingest_directory__mutmut_51 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_52'] = x_ingest_directory__mutmut_52 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_53'] = x_ingest_directory__mutmut_53 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_54'] = x_ingest_directory__mutmut_54 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_55'] = x_ingest_directory__mutmut_55 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_56'] = x_ingest_directory__mutmut_56 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_57'] = x_ingest_directory__mutmut_57 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_58'] = x_ingest_directory__mutmut_58 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_59'] = x_ingest_directory__mutmut_59 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_60'] = x_ingest_directory__mutmut_60 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_61'] = x_ingest_directory__mutmut_61 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_62'] = x_ingest_directory__mutmut_62 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_63'] = x_ingest_directory__mutmut_63 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_64'] = x_ingest_directory__mutmut_64 # type: ignore # mutmut generated
mutants_x_ingest_directory__mutmut['x_ingest_directory__mutmut_65'] = x_ingest_directory__mutmut_65 # type: ignore # mutmut generated

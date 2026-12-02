from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Protocol, Sequence
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass(frozen=True)
class SourceRequest:
    query: str
    routes: Sequence[str]
    entities: Dict[str, Any] = field(default_factory=dict)
    db: Any = None
    current_user: Any = None
    user_id: Optional[int] = None
    limit: int = 5
mutants_xǁEvidenceRecordǁto_dict__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@dataclass(frozen=True)
class EvidenceRecord:
    source_id: str
    record_id: str
    title: str
    section: str
    content: str
    category: str
    trust_level: str = "official"
    source_url: Optional[str] = None
    last_updated: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    @_mutmut_mutated(mutants_xǁEvidenceRecordǁto_dict__mutmut)
    def to_dict(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_orig(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_1(self) -> Dict[str, Any]:
        return {
            "XXdoc_idXX": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_2(self) -> Dict[str, Any]:
        return {
            "DOC_ID": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_3(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "XXchunk_idXX": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_4(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "CHUNK_ID": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_5(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "XXtitleXX": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_6(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "TITLE": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_7(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "XXsectionXX": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_8(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "SECTION": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_9(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "XXcontentXX": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_10(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "CONTENT": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_11(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "XXdoc_typeXX": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_12(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "DOC_TYPE": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_13(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "XXtrust_levelXX": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_14(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "TRUST_LEVEL": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_15(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "XXsource_urlXX": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_16(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "SOURCE_URL": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_17(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url and "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_18(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "XXXX",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_19(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "XXlast_updatedXX": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_20(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "LAST_UPDATED": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_21(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated and "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_22(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "XXXX",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_23(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "XXscoreXX": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_24(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "SCORE": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_25(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 2.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_26(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "XXsource_idXX": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_27(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "SOURCE_ID": self.source_id,
            "record_id": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_28(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "XXrecord_idXX": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_29(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "RECORD_ID": self.record_id,
            "metadata": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_30(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "XXmetadataXX": self.metadata,
        }

    def xǁEvidenceRecordǁto_dict__mutmut_31(self) -> Dict[str, Any]:
        return {
            "doc_id": self.record_id,
            "chunk_id": None,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "doc_type": self.category,
            "trust_level": self.trust_level,
            "source_url": self.source_url or "",
            "last_updated": self.last_updated or "",
            "score": 1.0,
            "source_id": self.source_id,
            "record_id": self.record_id,
            "METADATA": self.metadata,
        }

mutants_xǁEvidenceRecordǁto_dict__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_1'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_1') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_2'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_2') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_3'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_3') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_4'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_4') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_5'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_5') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_6'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_6') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_7'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_7') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_8'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_8') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_9'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_9') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_10'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_10') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_11'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_11') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_12'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_12') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_13'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_13') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_14'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_14') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_15'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_15') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_16'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_16') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_17'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_17') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_18'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_18') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_19'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_19') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_20'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_20') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_21'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_21') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_22'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_22') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_23'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_23') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_24'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_24') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_25'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_25') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_26'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_26') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_27'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_27') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_28'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_28') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_29'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_29') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_30'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_30') # type: ignore # mutmut generated
mutants_xǁEvidenceRecordǁto_dict__mutmut['xǁEvidenceRecordǁto_dict__mutmut_31'] = _mutmut_get_class_attribute(EvidenceRecord, 'xǁEvidenceRecordǁto_dict__mutmut_31') # type: ignore # mutmut generated


class KnowledgeSource(Protocol):
    source_id: str

    async def retrieve(self, request: SourceRequest) -> List[EvidenceRecord]: ...

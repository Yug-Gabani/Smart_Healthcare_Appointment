import re
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Sequence

from backend.app.chatbot.sources.contracts import EvidenceRecord, SourceRequest

_STOP_WORDS = {
    "the", "and", "for", "with", "what", "when", "where", "does", "how", "can",
    "could", "please", "about", "tell", "me", "you", "your", "is", "are", "or",
    "not", "healthy", "unhealthy", "health", "good", "bad", "safe", "harmful",
    "common", "cause", "causes", "benefit", "benefits", "why", "should", "would",
}
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class MarkdownKnowledgeSource:
    @_mutmut_mutated(mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut)
    def __init__(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_orig(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_1(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 6):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_2(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_3(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"XXapplicationXX", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_4(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"APPLICATION", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_5(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "XXmedicalXX"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_6(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "MEDICAL"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_7(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = None
        self.category = category
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_8(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = None
        self.paths = tuple(paths)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_9(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = None
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_10(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(None)
        self.top_k = top_k
    def xǁMarkdownKnowledgeSourceǁ__init____mutmut_11(self, source_id: str, category: str, paths: Sequence[str], top_k: int = 5):
        if category not in {"application", "medical"}:
            raise ValueError("Markdown source category must be application or medical")
        self.source_id = source_id
        self.category = category
        self.paths = tuple(paths)
        self.top_k = None

    @_mutmut_mutated(mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut)
    async def retrieve(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_orig(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_1(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = None
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_2(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if (self.category == "application") and False else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_3(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if (self.category == "application") or True else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_4(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "XXwebsite_helpXX" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_5(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "WEBSITE_HELP" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_6(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" not in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_7(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category != "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_8(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "XXapplicationXX" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_9(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "APPLICATION" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_10(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            None
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_11(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(None)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_12(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"XXhealth_generalXX", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_13(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"HEALTH_GENERAL", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_14(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "XXmedicine_infoXX", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_15(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "MEDICINE_INFO", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_16(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "XXtriage_handoffXX"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_17(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "TRIAGE_HANDOFF"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_18(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_19(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = None
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_20(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(None, request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_21(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", None)
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_22(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_23(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", )
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_24(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"XX[\w]+XX", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_25(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.upper())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_26(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 or term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_27(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) >= 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_28(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 3 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_29(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_30(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = None
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_31(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.upper()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_32(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "XXbpXX" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_33(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "BP" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_34(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" not in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_35(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(None, q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_36(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", None):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_37(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_38(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", ):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_39(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"XX[\w]+XX", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_40(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(None)
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_41(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["XXbloodXX", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_42(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["BLOOD", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_43(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "XXpressureXX", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_44(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "PRESSURE", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_45(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "XXhypertensionXX"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_46(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "HYPERTENSION"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_47(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "XXdiabeticXX" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_48(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "DIABETIC" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_49(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" not in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_50(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower and "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_51(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "XXmoleXX" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_52(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "MOLE" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_53(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" not in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_54(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "XXmelanomaXX" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_55(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "MELANOMA" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_56(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" not in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_57(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = None
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_58(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(None)
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_59(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(None))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_60(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = None
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_61(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" or bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_62(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category != "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_63(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "XXapplicationXX" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_64(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "APPLICATION" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_65(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(None)
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_66(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            None,
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_67(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            None,
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_68(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_69(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_70(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"XX\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\bXX",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_71(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(FIND|SEARCH|LOCATE)\b.{0,50}\bDOCTOR|\bDOCTOR\b.{0,50}\b(FIND|SEARCH|LOCATE)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_72(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.upper(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_73(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = None
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_74(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = None
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_75(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(None)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_76(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_77(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = None
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_78(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] * path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_79(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(None).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_80(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[5] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_81(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_82(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = None
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_83(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding=None).strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_84(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="XXutf-8XX").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_85(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="UTF-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_86(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_87(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = None
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_88(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(None, content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_89(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", None, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_90(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, None)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_91(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_92(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_93(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, )
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_94(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"XX^#\s+(.+)$XX", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_95(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = None
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_96(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if (title_match) and False else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_97(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if (title_match) or True else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_98(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(None).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_99(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(2).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_100(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace(None, " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_101(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", None).title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_102(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace(" ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_103(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", ).title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_104(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("XX_XX", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_105(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", "XX XX").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_106(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = None
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_107(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(None)
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_108(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(None, content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_109(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", None, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_110(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, None))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_111(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_112(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_113(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, ))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_114(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"XX^#{1,3}\s+(.+)$XX", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_115(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = None
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_116(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(None):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_117(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = None
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_118(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if (index + 1 < len(headings)) and False else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_119(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if (index + 1 < len(headings)) or True else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_120(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index - 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_121(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 2].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_122(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index - 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_123(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 2 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_124(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 <= len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_125(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = None
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_126(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title or content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_127(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(None).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_128(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(2).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_129(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() != title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_130(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(None)
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_131(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("XXGeneralXX", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_132(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("general", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_133(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("GENERAL", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_134(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        break
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_135(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(None).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_136(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(2).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_137(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() != title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_138(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        break
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_139(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append(None)
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_140(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(None).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_141(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(2).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_142(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = None
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_143(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(None)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_144(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(None) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_145(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.upper().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_146(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor or re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_147(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    None,
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_148(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    None,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_149(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    None,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_150(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_151(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_152(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_153(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"XX\b(doctors page|locate a specialist|find a specialist)\bXX",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_154(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(DOCTORS PAGE|LOCATE A SPECIALIST|FIND A SPECIALIST)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_155(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score = 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_156(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score -= 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_157(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 21
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_158(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append(None)
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_159(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=None)
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_160(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: None)
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_161(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (+item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_162(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[1], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_163(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.upper(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_164(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[2].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_165(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].upper()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_166(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[4].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_167(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = None
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_168(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(None).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_169(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = None
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_170(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(None, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_171(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, None)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_172(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_173(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, )
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_174(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category != "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_175(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "XXapplicationXX":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_176(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "APPLICATION":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_177(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = None
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_178(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(None, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_179(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, None)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_180(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_181(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, )
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_182(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 2)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_183(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=None,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_184(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=None,
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_185(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=None,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_186(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=None,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_187(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=None,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_188(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=None,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_189(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level=None,
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_190(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=None,
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_191(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=None,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_192(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata=None,
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_193(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_194(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_195(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_196(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_197(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_198(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_199(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_200(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_201(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_202(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_203(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if (self.category == "application") and False else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_204(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if (self.category == "application") or True else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_205(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="XXofficialXX" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_206(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="OFFICIAL" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_207(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category != "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_208(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "XXapplicationXX" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_209(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "APPLICATION" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_210(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "XXverified_clinicalXX",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_211(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "VERIFIED_CLINICAL",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_212(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"XXevidence_kindXX": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_213(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"EVIDENCE_KIND": "document", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_214(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "XXdocumentXX", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_215(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "DOCUMENT", "file_name": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_216(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "XXfile_nameXX": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

    async def xǁMarkdownKnowledgeSourceǁretrieve__mutmut_217(self, request: SourceRequest) -> List[EvidenceRecord]:
        applicable = "website_help" in request.routes if self.category == "application" else bool(
            {"health_general", "medicine_info", "triage_handoff"}.intersection(request.routes)
        )
        if not applicable:
            return []
        terms = [
            term for term in re.findall(r"[\w]+", request.query.lower())
            if len(term) > 2 and term not in _STOP_WORDS
        ]
        q_lower = request.query.lower()
        if "bp" in re.findall(r"[\w]+", q_lower):
            terms.extend(["blood", "pressure", "hypertension"])
        if "diabetic" in q_lower:
            terms.extend(["diabetes", "hba1c", "metformin"])
        if "mole" in q_lower or "melanoma" in q_lower:
            terms.extend(["melanoma", "dermatology", "abcde"])
        terms = list(dict.fromkeys(terms))
        finding_doctor = self.category == "application" and bool(re.search(
            r"\b(find|search|locate)\b.{0,50}\bdoctor|\bdoctor\b.{0,50}\b(find|search|locate)\b",
            request.query.lower(),
        ))
        ranked = []
        for configured_path in self.paths:
            path = Path(configured_path)
            if not path.is_absolute():
                path = Path(__file__).resolve().parents[4] / path
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()
            headings = list(re.finditer(r"^#{1,3}\s+(.+)$", content, re.MULTILINE))
            sections = []
            if headings:
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                    section_text = content[heading.start():end].strip()
                    if heading.group(1).strip() == title and content[heading.end():end].strip():
                        sections.append(("General", content[heading.end():end].strip()))
                        continue
                    if heading.group(1).strip() == title:
                        continue
                    sections.append((heading.group(1).strip(), section_text))
            else:
                sections.append(("General", content))
            for section_name, section_text in sections:
                score = sum(section_text.lower().count(term) for term in terms)
                if finding_doctor and re.search(
                    r"\b(doctors page|locate a specialist|find a specialist)\b",
                    section_text,
                    re.IGNORECASE,
                ):
                    # Prefer the actual navigation instructions over doctor
                    # portal/profile material that happens to repeat "doctor".
                    score += 20
                if score:
                    ranked.append((score, path, title, section_name, section_text))
        ranked.sort(key=lambda item: (-item[0], item[1].name.lower(), item[3].lower()))
        now = datetime.now(timezone.utc).date().isoformat()
        result_limit = min(request.limit, self.top_k)
        if self.category == "application":
            result_limit = min(result_limit, 1)
        return [
            EvidenceRecord(
                source_id=self.source_id,
                record_id=f"{self.source_id}:{path.name}:{section_name}",
                title=title,
                section=section_name,
                content=section_text,
                category=self.category,
                trust_level="official" if self.category == "application" else "verified_clinical",
                source_url=f"/docs/{path.name}",
                last_updated=now,
                metadata={"evidence_kind": "document", "FILE_NAME": path.name},
            )
            for score, path, title, section_name, section_text in ranked[:result_limit]
        ]

mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_1'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_2'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_2') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_3'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_3') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_4'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_4') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_5'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_5') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_6'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_6') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_7'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_7') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_8'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_8') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_9'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_9') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_10'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_10') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁ__init____mutmut['xǁMarkdownKnowledgeSourceǁ__init____mutmut_11'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁ__init____mutmut_11') # type: ignore # mutmut generated

mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_1'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_1') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_2'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_2') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_3'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_3') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_4'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_4') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_5'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_5') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_6'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_6') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_7'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_7') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_8'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_8') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_9'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_9') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_10'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_10') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_11'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_11') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_12'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_12') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_13'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_13') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_14'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_14') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_15'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_15') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_16'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_16') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_17'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_17') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_18'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_18') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_19'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_19') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_20'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_20') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_21'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_21') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_22'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_22') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_23'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_23') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_24'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_24') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_25'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_25') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_26'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_26') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_27'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_27') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_28'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_28') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_29'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_29') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_30'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_30') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_31'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_31') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_32'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_32') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_33'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_33') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_34'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_34') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_35'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_35') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_36'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_36') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_37'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_37') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_38'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_38') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_39'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_39') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_40'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_40') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_41'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_41') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_42'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_42') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_43'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_43') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_44'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_44') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_45'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_45') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_46'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_46') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_47'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_47') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_48'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_48') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_49'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_49') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_50'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_50') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_51'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_51') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_52'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_52') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_53'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_53') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_54'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_54') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_55'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_55') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_56'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_56') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_57'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_57') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_58'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_58') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_59'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_59') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_60'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_60') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_61'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_61') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_62'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_62') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_63'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_63') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_64'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_64') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_65'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_65') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_66'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_66') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_67'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_67') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_68'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_68') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_69'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_69') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_70'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_70') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_71'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_71') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_72'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_72') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_73'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_73') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_74'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_74') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_75'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_75') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_76'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_76') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_77'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_77') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_78'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_78') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_79'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_79') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_80'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_80') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_81'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_81') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_82'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_82') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_83'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_83') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_84'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_84') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_85'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_85') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_86'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_86') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_87'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_87') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_88'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_88') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_89'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_89') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_90'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_90') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_91'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_91') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_92'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_92') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_93'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_93') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_94'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_94') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_95'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_95') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_96'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_96') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_97'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_97') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_98'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_98') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_99'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_99') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_100'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_100') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_101'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_101') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_102'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_102') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_103'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_103') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_104'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_104') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_105'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_105') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_106'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_106') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_107'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_107') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_108'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_108') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_109'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_109') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_110'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_110') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_111'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_111') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_112'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_112') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_113'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_113') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_114'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_114') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_115'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_115') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_116'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_116') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_117'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_117') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_118'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_118') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_119'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_119') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_120'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_120') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_121'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_121') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_122'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_122') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_123'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_123') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_124'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_124') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_125'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_125') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_126'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_126') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_127'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_127') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_128'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_128') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_129'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_129') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_130'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_130') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_131'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_131') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_132'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_132') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_133'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_133') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_134'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_134') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_135'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_135') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_136'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_136') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_137'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_137') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_138'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_138') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_139'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_139') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_140'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_140') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_141'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_141') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_142'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_142') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_143'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_143') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_144'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_144') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_145'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_145') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_146'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_146') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_147'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_147') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_148'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_148') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_149'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_149') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_150'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_150') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_151'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_151') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_152'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_152') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_153'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_153') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_154'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_154') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_155'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_155') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_156'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_156') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_157'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_157') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_158'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_158') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_159'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_159') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_160'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_160') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_161'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_161') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_162'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_162') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_163'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_163') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_164'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_164') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_165'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_165') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_166'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_166') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_167'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_167') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_168'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_168') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_169'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_169') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_170'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_170') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_171'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_171') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_172'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_172') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_173'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_173') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_174'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_174') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_175'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_175') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_176'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_176') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_177'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_177') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_178'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_178') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_179'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_179') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_180'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_180') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_181'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_181') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_182'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_182') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_183'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_183') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_184'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_184') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_185'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_185') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_186'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_186') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_187'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_187') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_188'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_188') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_189'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_189') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_190'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_190') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_191'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_191') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_192'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_192') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_193'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_193') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_194'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_194') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_195'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_195') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_196'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_196') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_197'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_197') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_198'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_198') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_199'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_199') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_200'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_200') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_201'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_201') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_202'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_202') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_203'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_203') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_204'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_204') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_205'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_205') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_206'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_206') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_207'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_207') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_208'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_208') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_209'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_209') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_210'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_210') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_211'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_211') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_212'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_212') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_213'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_213') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_214'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_214') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_215'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_215') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_216'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_216') # type: ignore # mutmut generated
mutants_xǁMarkdownKnowledgeSourceǁretrieve__mutmut['xǁMarkdownKnowledgeSourceǁretrieve__mutmut_217'] = _mutmut_get_class_attribute(MarkdownKnowledgeSource, 'xǁMarkdownKnowledgeSourceǁretrieve__mutmut_217') # type: ignore # mutmut generated

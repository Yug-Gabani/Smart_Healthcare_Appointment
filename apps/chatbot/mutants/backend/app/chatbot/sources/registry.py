import json
import logging
from dataclasses import dataclass, field
from typing import Any, List, Sequence

from backend.app.chatbot.sources.contracts import EvidenceRecord, KnowledgeSource, SourceRequest
from backend.app.chatbot.sources.csv_source import CsvKnowledgeSource
from backend.app.chatbot.sources.markdown_source import MarkdownKnowledgeSource
from backend.app.chatbot.sources.postgres_source import PostgresToolKnowledgeSource

logger = logging.getLogger("pulsecare.chatbot.sources")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass
class SourceResults:
    records: List[EvidenceRecord] = field(default_factory=list)
    failed_sources: List[str] = field(default_factory=list)
mutants_xǁSourceRegistryǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁregister__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class SourceRegistry:
    @_mutmut_mutated(mutants_xǁSourceRegistryǁ__init____mutmut)
    def __init__(self, sources: Sequence[KnowledgeSource] = ()):
        self._sources = list(sources)
    def xǁSourceRegistryǁ__init____mutmut_orig(self, sources: Sequence[KnowledgeSource] = ()):
        self._sources = list(sources)
    def xǁSourceRegistryǁ__init____mutmut_1(self, sources: Sequence[KnowledgeSource] = ()):
        self._sources = None
    def xǁSourceRegistryǁ__init____mutmut_2(self, sources: Sequence[KnowledgeSource] = ()):
        self._sources = list(None)

    @_mutmut_mutated(mutants_xǁSourceRegistryǁregister__mutmut)
    def register(self, source: KnowledgeSource) -> None:
        if any(s.source_id == source.source_id for s in self._sources):
            raise ValueError(f"Duplicate knowledge source id: {source.source_id}")
        self._sources.append(source)

    def xǁSourceRegistryǁregister__mutmut_orig(self, source: KnowledgeSource) -> None:
        if any(s.source_id == source.source_id for s in self._sources):
            raise ValueError(f"Duplicate knowledge source id: {source.source_id}")
        self._sources.append(source)

    def xǁSourceRegistryǁregister__mutmut_1(self, source: KnowledgeSource) -> None:
        if any(None):
            raise ValueError(f"Duplicate knowledge source id: {source.source_id}")
        self._sources.append(source)

    def xǁSourceRegistryǁregister__mutmut_2(self, source: KnowledgeSource) -> None:
        if any(s.source_id != source.source_id for s in self._sources):
            raise ValueError(f"Duplicate knowledge source id: {source.source_id}")
        self._sources.append(source)

    def xǁSourceRegistryǁregister__mutmut_3(self, source: KnowledgeSource) -> None:
        if any(s.source_id == source.source_id for s in self._sources):
            raise ValueError(f"Duplicate knowledge source id: {source.source_id}")
        self._sources.append(None)

    @_mutmut_mutated(mutants_xǁSourceRegistryǁretrieve__mutmut)
    async def retrieve(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_orig(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_1(self, request: SourceRequest) -> SourceResults:
        result = None
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_2(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(None)
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_3(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(None))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_4(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning(None, source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_5(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", None, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_6(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, None)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_7(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning(source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_8(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_9(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, )
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_10(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("XXKnowledge source '%s' unavailable (%s).XX", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_11(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_12(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("KNOWLEDGE SOURCE '%S' UNAVAILABLE (%S).", source.source_id, type(exc).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_13(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(None).__name__)
                result.failed_sources.append(source.source_id)
        return result

    async def xǁSourceRegistryǁretrieve__mutmut_14(self, request: SourceRequest) -> SourceResults:
        result = SourceResults()
        for source in self._sources:
            try:
                result.records.extend(await source.retrieve(request))
            except Exception as exc:
                # Provider/file/database details can contain sensitive values; log only safe identifiers.
                logger.warning("Knowledge source '%s' unavailable (%s).", source.source_id, type(exc).__name__)
                result.failed_sources.append(None)
        return result

mutants_xǁSourceRegistryǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁ__init____mutmut['xǁSourceRegistryǁ__init____mutmut_1'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁ__init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁ__init____mutmut['xǁSourceRegistryǁ__init____mutmut_2'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁ__init____mutmut_2') # type: ignore # mutmut generated

mutants_xǁSourceRegistryǁregister__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁregister__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁregister__mutmut['xǁSourceRegistryǁregister__mutmut_1'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁregister__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁregister__mutmut['xǁSourceRegistryǁregister__mutmut_2'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁregister__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁregister__mutmut['xǁSourceRegistryǁregister__mutmut_3'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁregister__mutmut_3') # type: ignore # mutmut generated

mutants_xǁSourceRegistryǁretrieve__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_1'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_2'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_3'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_4'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_5'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_6'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_7'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_8'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_9'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_10'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_11'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_12'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_13'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSourceRegistryǁretrieve__mutmut['xǁSourceRegistryǁretrieve__mutmut_14'] = _mutmut_get_class_attribute(SourceRegistry, 'xǁSourceRegistryǁretrieve__mutmut_14') # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_source_registry__mutmut)
def build_source_registry(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_orig(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_1(config: Any) -> SourceRegistry:
    registry = None
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_2(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(None)

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_3(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = None
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_4(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(None)
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_5(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON and "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_6(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "XX[]XX")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_7(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_8(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("XXpulsecare-application-filesXX", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_9(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("PULSECARE-APPLICATION-FILES", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_10(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "XXapplicationXX", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_11(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "APPLICATION", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_12(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("XXpulsecare-medical-filesXX", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_13(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("PULSECARE-MEDICAL-FILES", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_14(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "XXmedicalXX", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_15(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "MEDICAL", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_16(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = None
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_17(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(None)
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_18(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json and "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_19(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "XX[]XX")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_20(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) and not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_21(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_22(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_23(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(None):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_24(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(None)
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_25(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(None, category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_26(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, None, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_27(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, None))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_28(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(category, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_29(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, paths))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry


def x_build_source_registry__mutmut_30(config: Any) -> SourceRegistry:
    registry = SourceRegistry()
    registry.register(PostgresToolKnowledgeSource())

    try:
        csv_configs = json.loads(config.CHATBOT_CSV_SOURCES_JSON or "[]")
        if not isinstance(csv_configs, list):
            raise ValueError("CSV source configuration must be a list")
    except (ValueError, TypeError):
        logger.warning("CSV knowledge source configuration is invalid; optional CSV sources are disabled.")
        csv_configs = []
    for item in csv_configs:
        try:
            registry.register(CsvKnowledgeSource.from_config(item))
        except (TypeError, ValueError, KeyError):
            logger.warning("A CSV knowledge source configuration is invalid and was skipped.")

    for source_id, category, paths_json in (
        ("pulsecare-application-files", "application", config.PULSECARE_KNOWLEDGE_FILES_JSON),
        ("pulsecare-medical-files", "medical", config.MEDICAL_KNOWLEDGE_FILES_JSON),
    ):
        try:
            paths = json.loads(paths_json or "[]")
            if not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
                raise ValueError("File paths must be a list of strings")
            registry.register(MarkdownKnowledgeSource(source_id, category, ))
        except (ValueError, TypeError):
            logger.warning("Knowledge file configuration for '%s' is invalid; source disabled.", source_id)
    return registry

mutants_x_build_source_registry__mutmut['_mutmut_orig'] = x_build_source_registry__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_1'] = x_build_source_registry__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_2'] = x_build_source_registry__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_3'] = x_build_source_registry__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_4'] = x_build_source_registry__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_5'] = x_build_source_registry__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_6'] = x_build_source_registry__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_7'] = x_build_source_registry__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_8'] = x_build_source_registry__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_9'] = x_build_source_registry__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_10'] = x_build_source_registry__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_11'] = x_build_source_registry__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_12'] = x_build_source_registry__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_13'] = x_build_source_registry__mutmut_13 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_14'] = x_build_source_registry__mutmut_14 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_15'] = x_build_source_registry__mutmut_15 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_16'] = x_build_source_registry__mutmut_16 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_17'] = x_build_source_registry__mutmut_17 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_18'] = x_build_source_registry__mutmut_18 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_19'] = x_build_source_registry__mutmut_19 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_20'] = x_build_source_registry__mutmut_20 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_21'] = x_build_source_registry__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_22'] = x_build_source_registry__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_23'] = x_build_source_registry__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_24'] = x_build_source_registry__mutmut_24 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_25'] = x_build_source_registry__mutmut_25 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_26'] = x_build_source_registry__mutmut_26 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_27'] = x_build_source_registry__mutmut_27 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_28'] = x_build_source_registry__mutmut_28 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_29'] = x_build_source_registry__mutmut_29 # type: ignore # mutmut generated
mutants_x_build_source_registry__mutmut['x_build_source_registry__mutmut_30'] = x_build_source_registry__mutmut_30 # type: ignore # mutmut generated
